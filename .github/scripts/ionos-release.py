"""Prüft freigegebene statische Releases und veröffentlicht sie per SFTP."""
import hashlib
import io
import os
import posixpath
import re
import subprocess
import sys
import tempfile
import urllib.error
import urllib.request
import uuid
from html.parser import HTMLParser
from xml.etree import ElementTree

DOMAIN = "https://true-flow-strategy.de"
PAGES = ("index.html", "leistungen.html", "referenzen.html", "ueber-mich.html",
         "kontakt.html", "impressum.html", "datenschutz.html", "404.html")
CONFIG = (".htaccess", "robots.txt", "sitemap.xml")
LICENSES = tuple(f"media/fonts/{family}-OFL.txt" for family in
                 ("inter", "playfair-display", "space-grotesk"))
ASSET = re.compile(r"(?:[a-z][a-z0-9-]*\.(?:css|js)|media/(?:[A-Za-z0-9_-]+\.(?:webp|jpeg|png|svg|pdf)|fonts/[a-z0-9-]+\.woff2))")
CSS_URL = re.compile(r"""url\(\s*['"]?([^\s'")]+)['"]?\s*\)""")
TAG = re.compile(r"v\d+\.\d+\.\d+")
SHA = re.compile(r"[0-9a-f]{40}")
CACHE_HEADERS = b"""
<IfModule mod_headers.c>
  <FilesMatch "\\.(html|css|js|pdf)$">
    Header always set Cache-Control "no-cache, must-revalidate"
  </FilesMatch>
</IfModule>
"""
VERSIONED = (".css", ".js", ".pdf")


def require(condition, message):
    if not condition:
        raise ValueError(message)


def setting(name):
    value = os.environ.get(name, "")
    require(value, f"GitHub-Einstellung fehlt: {name}")
    return value


def git(*args):
    return subprocess.check_output(["git", *args])


class Page(HTMLParser):
    def __init__(self, data):
        super().__init__()
        self.resources = []
        self.links = []
        self.anchors = set()
        self.canonical = None
        self.robots = []
        self.feed(data.decode("utf-8"))

    def handle_starttag(self, tag, attributes):
        attr = dict(attributes)
        if attr.get("id"):
            self.anchors.add(attr["id"])
        if tag == "a" and attr.get("href"):
            self.links.append(attr["href"])
        if tag == "link":
            rel = attr.get("rel", "")
            if rel == "canonical":
                self.canonical = attr["href"]
            elif attr.get("href"):
                self.resources.append(attr["href"])
        if tag == "meta" and attr.get("name", "").lower() == "robots":
            self.robots.append(attr.get("content", ""))
        if tag == "meta" and (attr.get("property") == "og:image" or attr.get("name") == "twitter:image"):
            image = attr["content"]
            require(image.startswith(DOMAIN + "/"), "Social-Media-Bild liegt außerhalb der Hauptdomain.")
            self.resources.append(image.removeprefix(DOMAIN))
        require(tag not in {"iframe", "embed", "object", "base"}, f"Unerwartetes Element in Produktionsseite: {tag}")
        if attr.get("src"):
            self.resources.append(attr["src"])
        if attr.get("srcset"):
            self.resources.extend(item.strip().split()[0] for item in attr["srcset"].split(","))
        if attr.get("style"):
            self.resources.extend(CSS_URL.findall(attr["style"]))


def local_path(reference, parent):
    if reference.startswith("/"):
        return posixpath.normpath(reference.lstrip("/"))
    return posixpath.normpath(posixpath.join(posixpath.dirname(parent), reference))


def content_version(data):
    return hashlib.sha256(data).hexdigest()[:16]


def index_settings_unchanged(current, candidate):
    return (canonical_text(current).removesuffix(CACHE_HEADERS)
            == canonical_text(candidate).removesuffix(CACHE_HEADERS))


def validate(files):
    required = set(PAGES + CONFIG + LICENSES)
    require(required <= files.keys(), "Pflichtdateien fehlen in Production.")
    require(all(files.values()), "Leere Datei in Production.")
    parsed = {name: Page(files[name]) for name in PAGES}
    managed_cache = canonical_text(files[".htaccess"]).endswith(CACHE_HEADERS)

    def asset(reference, parent):
        require(not reference.startswith("//") and not re.match(r"[a-zA-Z][\w+.-]*:", reference),
                f"Automatisch geladene externe Ressource in {parent}.")
        path, separator, query = reference.partition("?")
        name = local_path(path, parent)
        require(ASSET.fullmatch(name) and name in files, f"Unzulässige oder fehlende Ressource in {parent}: {name}")
        if separator or (managed_cache and name.endswith(VERSIONED)):
            require(name.endswith(VERSIONED) and query == "v=" + content_version(files[name]),
                    f"Fehlende oder falsche Dateiversion in {parent}: {name}")
        if name in required:
            return
        required.add(name)
        if name.endswith(".css"):
            css = files[name].decode("utf-8")
            require(not re.search(r"@import\b", css, re.I), f"Unerwarteter CSS-Import in {name}.")
            for url in CSS_URL.findall(css):
                asset(url, name)

    for name, page in parsed.items():
        public_url = DOMAIN + "/" + ("" if name == "index.html" else name)
        require(name == "404.html" or page.canonical == public_url, f"Canonical stimmt nicht: {name}")
        require(b'class="proto-flag"' not in files[name], f"Prototyp-Hinweis in {name}.")
        for resource in page.resources:
            asset(resource, name)
        for link in page.links:
            if link.startswith(("https://", "mailto:", "tel:")):
                continue
            require(not link.startswith("//"), f"Unerwartetes Linkziel in {name}.")
            target, separator, anchor = link.partition("#")
            target = local_path(target, name) if target else name
            if target == ".":
                target = "index.html"
            if target in parsed:
                require(not separator or anchor in parsed[target].anchors, f"Defekte Sprungmarke in {name}: {link}")
            else:
                asset(link, name)
    require(files.keys() == required, "Production enthält unreferenzierte oder nicht freigegebene Dateien.")
    guide = "media/BPM_Fast_Track_Management_Guide.pdf"
    require(guide in files and files[guide].startswith(b"%PDF-"), "Management Guide fehlt oder ist kein PDF.")
    sitemap = ElementTree.fromstring(files["sitemap.xml"])
    locations = [node.text for node in sitemap.findall("{*}url/{*}loc")]
    require(locations == [DOMAIN + "/" + ("" if name == "index.html" else name) for name in PAGES[:-1]],
            "Die Sitemap entspricht nicht den sieben öffentlichen Seiten.")
    require(b"ErrorDocument 404 /404.html" in files[".htaccess"], "404-Konfiguration fehlt.")
    require(any("noindex" in value.lower() for value in parsed["404.html"].robots), "404 muss noindex behalten.")
    print(f"Production validiert: {len(files)} Dateien.")
    return parsed


def release():
    tag = setting("RELEASE_TAG")
    require(TAG.fullmatch(tag), "Ungültiges Release-Tag-Format.")
    tag_id = git("rev-parse", "--verify", f"refs/tags/{tag}^{{tag}}").decode().strip()
    require(SHA.fullmatch(tag_id), "Annotierter Tag konnte nicht fixiert werden.")
    sha = git("rev-parse", "--verify", f"{tag_id}^{{commit}}").decode().strip()
    require(SHA.fullmatch(sha), "Release-Commit konnte nicht fixiert werden.")
    result = {}
    for entry in git("ls-tree", "-r", "-z", sha, "--", "Production").split(b"\0"):
        if not entry:
            continue
        metadata, raw_path = entry.split(b"\t", 1)
        mode, kind, oid = metadata.decode().split()
        name = raw_path.decode().removeprefix("Production/")
        require(mode == "100644" and kind == "blob", "Nur reguläre, nicht ausführbare Dateien sind zulässig.")
        require(name in PAGES + CONFIG + LICENSES or ASSET.fullmatch(name), "Unzulässige Datei in Production.")
        require(int(git("cat-file", "-s", oid)) <= 50_000_000, "Produktionsdatei überschreitet das Größenlimit.")
        result[name] = git("cat-file", "blob", oid)
    print(f"Freigegebener Release: {tag} ({sha})")
    return result


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *_):
        return None


def live(path, expected=200, require_cache=False):
    url = DOMAIN + "/" + path
    opener = urllib.request.build_opener(NoRedirect)
    request = urllib.request.Request(url, headers={"Cache-Control": "no-cache"})
    try:
        response = opener.open(request, timeout=20)
    except urllib.error.HTTPError as error:
        response = error
    with response:
        require(response.code == expected, f"Unerwarteter HTTPS-Status für /{path}: {response.code}")
        if require_cache:
            directives = {part.strip().lower() for header in response.headers.get_all("Cache-Control", [])
                          for part in header.split(",")}
            require({"no-cache", "must-revalidate"} <= directives,
                    f"Cache-Header fehlen für /{path}.")
        return response.read(50_000_001), response.headers.get_all("X-Robots-Tag", [])


def canonical_text(data):
    return data.replace(b"\r\n", b"\n")


def remote_bytes(sftp, name):
    with sftp.open(name, "rb") as file:
        return file.read(50_000_001)


def prepare_target(sftp, operation):
    initial = sftp.normalize(".")
    require("\n" not in initial and "\r" not in initial, "Ungültiger SFTP-Pfad.")
    print(f"SFTP-Startverzeichnis: {initial}")
    candidate = os.environ.get("IONOS_SFTP_DIR", "") or "."
    require(candidate in (".", "/public"), "IONOS_SFTP_DIR muss . oder /public sein.")
    resolved = sftp.normalize(candidate)
    require("\n" not in resolved and "\r" not in resolved, "Ungültiger SFTP-Zielpfad.")
    print(f"SFTP-Ziel nach Auflösung: {resolved}")
    sftp.chdir(resolved)
    existing = set(sftp.listdir("."))
    markers = {"index.html", ".htaccess", "robots.txt", "media", "kontakt.html"}
    require(markers <= existing, "Im Ziel fehlen bekannte Dateien der Live-Website.")
    print("Kennzeichen der Live-Website im Ziel vorhanden.")
    confirmed = os.environ.get("IONOS_SFTP_EXPECTED_DIR", "")
    if operation == "deploy":
        require(confirmed and resolved == confirmed, "Das aufgelöste Zielverzeichnis ist nicht bestätigt.")
    return resolved


def ensure_directory(sftp, directory, root):
    if directory == ".":
        return
    ensure_directory(sftp, posixpath.dirname(directory) or ".", root)
    try:
        sftp.lstat(directory)
    except FileNotFoundError:
        sftp.mkdir(directory)
    require(sftp.normalize(directory) == posixpath.join(root, directory),
            "Ressourcenverzeichnis verweist außerhalb des vorgesehenen Pfads.")


def publish(sftp, root, files, parsed):
    require(index_settings_unchanged(remote_bytes(sftp, ".htaccess"), files[".htaccess"]),
            "Upload gestoppt: .htaccess unterscheidet sich außerhalb der verwalteten Cache-Regel.")
    require(canonical_text(remote_bytes(sftp, "robots.txt")) == canonical_text(files["robots.txt"]),
            "Upload gestoppt: robots.txt unterscheidet sich von der Live-Fassung.")
    current, _ = live("")
    require(canonical_text(current) == canonical_text(remote_bytes(sftp, "index.html")),
            "SFTP-Ziel und öffentliche Startseite stimmen nicht überein.")
    robots_headers = {}
    for name in PAGES:
        public_path = "" if name == "index.html" else name
        body, headers = live(public_path)
        require(Page(body).robots == parsed[name].robots, f"Upload gestoppt: Robots-Meta unterscheidet sich in {name}.")
        robots_headers[name] = headers
    robots_body, _ = live("robots.txt")
    require(canonical_text(robots_body) == canonical_text(files["robots.txt"]),
            "Öffentliche robots.txt stimmt nicht mit dem Release überein.")

    # Alle Dateien zuerst übertragen und prüfen. HTML und Konfiguration zuletzt aktivieren.
    order = sorted(files, key=lambda name: (name == "index.html", name in PAGES + CONFIG, name))
    staged = []
    for name in order:
        directory = posixpath.dirname(name) or "."
        ensure_directory(sftp, directory, root)
        temporary = posixpath.join(directory, f".tfs-upload-{uuid.uuid4().hex}")
        data = files[name]
        sftp.putfo(io.BytesIO(data), temporary, file_size=len(data))
        require(hashlib.sha256(remote_bytes(sftp, temporary)).digest() == hashlib.sha256(data).digest(),
                f"Prüfsumme der übertragenen Datei stimmt nicht: {name}")
        staged.append((temporary, name))
    for temporary, name in staged:
        try:
            sftp.lstat(name)
        except FileNotFoundError:
            sftp.rename(temporary, name)
        else:
            sftp.posix_rename(temporary, name)
    managed_cache = canonical_text(files[".htaccess"]).endswith(CACHE_HEADERS)
    for name in PAGES:
        body, headers = live("" if name == "index.html" else name, require_cache=managed_cache)
        require(canonical_text(body) == canonical_text(files[name]) and headers == robots_headers[name],
                f"Live-Prüfung fehlgeschlagen: {name}")
    for name in ("robots.txt", "sitemap.xml"):
        require(canonical_text(live(name)[0]) == canonical_text(files[name]), f"Live-Prüfung fehlgeschlagen: {name}")
    guide = "media/BPM_Fast_Track_Management_Guide.pdf"
    for name, data in files.items():
        if (managed_cache and name.endswith(VERSIONED)) or name == guide:
            url = f"{name}?v={content_version(data)}" if managed_cache else name
            require(live(url, require_cache=managed_cache)[0] == data, f"Live-Ressource weicht ab: {name}")
    require(canonical_text(live(f"fehlt/{uuid.uuid4().hex}", 404)[0]) == canonical_text(files["404.html"]),
            "Live-Prüfung fehlgeschlagen: 404-Seite.")
    print("Release übertragen. HTTPS, Seiteninhalte, Robots-Header, Sitemap, PDF und 404 geprüft.")


def run(operation):
    require(operation in ("connection", "deploy"), "Ungültiger Betriebsmodus.")
    if operation == "deploy":
        files = release()
        parsed = validate(files)

    import paramiko

    host = setting("IONOS_SFTP_HOST")
    require(re.fullmatch(r"[a-zA-Z0-9.-]+", host), "Ungültiger SFTP-Hostname.")
    with tempfile.TemporaryDirectory() as directory:
        known_hosts = os.path.join(directory, "known_hosts")
        with open(known_hosts, "w", encoding="utf-8") as file:
            file.write(setting("IONOS_SFTP_KNOWN_HOSTS").strip() + "\n")
        with paramiko.SSHClient() as client:
            client.load_host_keys(known_hosts)
            client.set_missing_host_key_policy(paramiko.RejectPolicy())
            client.connect(host, port=22, username=setting("IONOS_SFTP_USER"),
                           password=setting("IONOS_SFTP_PASSWORD"), allow_agent=False,
                           look_for_keys=False, timeout=15, banner_timeout=15, auth_timeout=15)
            with client.open_sftp() as sftp:
                sftp.get_channel().settimeout(30)
                root = prepare_target(sftp, operation)
                if operation == "deploy":
                    publish(sftp, root, files, parsed)
                else:
                    print("Verbindungstest erfolgreich. Es wurden keine Dateien geändert.")


if __name__ == "__main__":
    try:
        run(sys.argv[1])
    except ValueError as error:
        sys.exit(str(error))
    except Exception as error:
        sys.exit(f"Vorgang abgebrochen ({type(error).__name__}). Bei deploy den Webspace-Stand prüfen.")
