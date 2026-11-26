# -*- coding: utf-8 -*-
"""Erzeugt die Prototyp-Seiten aus gemeinsamem Header/Footer.
Die Trennung hier entspricht der späteren Astro-Struktur:
HEAD/HEADER/FOOTER = BaseLayout, die BODIES = src/pages/*.astro"""

FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com">\n'
 '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
 '<link href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@400;500;600;700'
 '&family=Inter:wght@400;500;600&family=Playfair+Display:ital,wght@0,500;0,700;1,500'
 '&display=swap" rel="stylesheet">')

NAVITEMS = [("leistungen.html","Leistungen"),("referenzen.html","Referenzen"),
            ("insights.html","Insights"),("ueber-mich.html","Über mich")]

def head(title, desc, current):
    nav = "".join(
        '<a href="%s"%s>%s</a>' % (h, ' aria-current="page"' if h==current else '', t)
        for h,t in NAVITEMS)
    return f"""<!DOCTYPE html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} – True Flow Strategy</title>
<meta name="description" content="{desc}">
<meta name="robots" content="noindex">
<!-- PROTOTYP: Schriften vom CDN, Produktion lokal gehostet (Roadmap 1.6) -->
{FONTS}
<link rel="stylesheet" href="style.css">
</head>
<body>
<a class="skip" href="#main">Zum Inhalt springen</a>
<header class="site-header">
  <div class="site-header__inner">
    <a class="wordmark" href="index.html">
      <span class="wordmark__ring" aria-hidden="true"></span>
      <span class="wordmark__text">True <em>flow</em> <small>strategy</small></span>
    </a>
    <nav class="nav" id="nav">{nav}<a class="btn btn--primary" href="kontakt.html">Kontakt</a></nav>
    <button class="burger" aria-label="Menü öffnen" aria-expanded="false" aria-controls="nav">
      <span></span><span></span><span></span></button>
  </div>
</header>
<main id="main">"""

CTA = """
<section class="cta-band">
  <div class="shell cta-band__inner">
    <h2>What&rsquo;s your <em>next step?</em></h2>
    <!-- Verlinkt später auf Calendly (Setup.md, Abschnitt 5) -->
    <a class="btn btn--primary" href="kontakt.html">Erstgespräch vereinbaren <span class="btn__arrow">&rarr;</span></a>
    <a class="btn btn--onDark" href="kontakt.html">E-Mail schreiben</a>
  </div>
</section>"""

def foot(flag):
    return f"""</main>
<footer class="site-footer">
  <div class="shell site-footer__inner">
    <span>&copy; 2026 True Flow Strategy &middot; Asja Wefelnberg</span>
    <nav><a href="#">Impressum</a><a href="#">Datenschutz</a><a href="#">LinkedIn</a></nav>
  </div>
</footer>
<div class="proto-flag">Prototyp · {flag} · Platzhalterinhalte</div>
<script>
var b=document.querySelector('.burger'),n=document.getElementById('nav');
b.addEventListener('click',function(){{
  var open=n.classList.toggle('is-open');
  b.setAttribute('aria-expanded',open);
}});
</script>
</body>
</html>"""

def page(fn, title, desc, current, body, flag):
    open(fn,'w').write(head(title,desc,current) + body + CTA + foot(flag))
    print("  ", fn)

# ===================================================================
# LEISTUNGEN
# ===================================================================
SERVICES = [
 ("01","BPM Strategy &amp; Architecture",
  "Eine Prozessarchitektur ist kein Diagramm, sondern ein Steuerungsinstrument. Ich entwickle "
  "die Struktur, die Ihre Prozesslandschaft führbar macht – ausgerichtet an Geschäftszielen "
  "statt an Modellierungswerkzeugen.",
  ["Prozesslandkarte und End-to-End-Sicht","BPM-Zielbild und Reifegradmodell",
   "Auswahl und Einordnung von Werkzeugen","Roadmap für den Aufbau"]),
 ("02","Governance &amp; Process Ownership",
  "Prozessmanagement wirkt erst, wenn Verantwortung eindeutig ist. Ich etabliere Rollen, "
  "Gremien und Entscheidungswege, die im Alltag tragen und nicht nur im Handbuch stehen.",
  ["Rollenmodell und Verantwortungsmatrix","Einführung von Process Ownership",
   "Gremienstruktur und Eskalationswege","Qualifizierung der Process Owner"]),
 ("03","Process-led Transformation",
  "Transformationsvorhaben scheitern selten an der Technik. Ich bringe die Prozesssicht in "
  "Veränderungsprojekte ein, damit Digitalisierung und Reorganisation auf belastbarem Grund stehen.",
  ["Prozessbasis für Digitalisierungsvorhaben","Begleitung von Reorganisationen",
   "Schnittstelle zwischen Fachbereich und IT","Change-Begleitung der Prozessarbeit"]),
 ("04","Process Excellence &amp; Optimization",
  "Verbesserung braucht Messbarkeit. Ich schaffe Transparenz über Leistung und Engstellen und "
  "verankere einen Verbesserungsrhythmus, der auch nach dem Projekt weiterläuft.",
  ["Prozessanalyse und Schwachstellenbewertung","Kennzahlen und Prozess-Controlling",
   "Optimierung einzelner End-to-End-Prozesse","Aufbau kontinuierlicher Verbesserung"]),
]
MODULES = [
 ("Einstieg","BPM Reality Check",
  "Strukturierte Standortbestimmung Ihrer Prozesslandschaft in fünf Dimensionen – mit klarer "
  "Einschätzung, wo Sie stehen und welche Schritte sich lohnen.",
  "Für Organisationen, die wissen wollen, wo sie wirklich stehen"),
 ("Aufbau","BPM Quickstart",
  "Kompakter Aufbau der Grundlagen: Prozesslandkarte, Rollenmodell und erste Governance – "
  "in einem überschaubaren Zeitraum statt als Großprojekt.",
  "Für Organisationen ohne etabliertes Prozessmanagement"),
 ("Skalierung","BPM Scale-up",
  "Weiterentwicklung eines bestehenden Prozessmanagements zu einer tragfähigen, "
  "unternehmensweiten Struktur mit durchgängiger Steuerung.",
  "Für Organisationen, deren BPM mit dem Wachstum nicht Schritt hält"),
 ("Verankerung","Strengthening Process Ownership",
  "Befähigung der Process Owner: Rollenklärung, Handwerkszeug und Begleitung, bis die "
  "Verantwortung tatsächlich gelebt wird.",
  "Für Organisationen mit Rollen auf dem Papier, aber ohne Wirkung"),
]
body = """
<section class="page-hero">
  <div class="shell grid">
    <div class="page-hero__text">
      <p class="breadcrumb"><a href="index.html">Startseite</a> <span>/</span> <span>Leistungen</span></p>
      <h1>Prozessarbeit, die <em>strategisch wirkt.</em></h1>
      <p class="lede">Vier Beratungsfelder und vier modulare Angebote – kombinierbar je nachdem,
      wo Ihre Organisation steht.</p>
    </div>
    <div class="page-hero__aside">
      <a class="btn btn--ghost" href="#module">Zu den modularen Angeboten <span class="btn__arrow">&darr;</span></a>
    </div>
  </div>
</section>

<section class="band">
  <div class="shell grid">
"""
for no, title, text, items in SERVICES:
    lis = "".join("<li>%s</li>" % i for i in items)
    body += f"""    <article class="service">
      <span class="service__no">{no}</span>
      <div><h2>{title}</h2><p>{text}</p></div>
      <ul class="service__list">{lis}</ul>
    </article>
"""
body += """  </div>
</section>

<section class="band band--quiet" id="module">
  <div class="shell grid">
    <div class="page-hero__text" style="margin-bottom:var(--s-4)">
      <p class="eyebrow">Modulare Angebote</p>
      <h2 style="font-size:var(--step-4)">Klar umrissene <em>Formate.</em></h2>
      <p class="lede">Jedes Modul hat einen definierten Rahmen und ein klares Ergebnis.</p>
    </div>
"""
for tag, title, text, forwhom in MODULES:
    body += f"""    <article class="module">
      <span class="module__tag">{tag}</span>
      <h3>{title}</h3><p>{text}</p>
      <p class="module__for">{forwhom}</p>
    </article>
"""
body += """  </div>
</section>"""
print("Erzeuge Seiten:")
page("leistungen.html","Leistungen","Vier Beratungsfelder und modulare Angebote im strategischen Business Process Management.","leistungen.html",body,"Leistungen")

# ===================================================================
# REFERENZEN – Übersicht
# ===================================================================
CASES = [
 ("Industrie","Konzernweite Prozessarchitektur",
  "Aufbau einer End-to-End-Prozesslandkarte als gemeinsame Grundlage für mehrere Standorte."),
 ("Medizintechnik","Governance und Process Ownership",
  "Einführung eines Rollenmodells mit verbindlichen Verantwortlichkeiten im regulierten Umfeld."),
 ("Telekommunikation","Prozessbasis für Automatisierung",
  "Strukturierung der Kernprozesse als belastbare Grundlage für nachgelagerte Automatisierung."),
 ("Technologie","BPM-Zielbild für ein wachsendes Unternehmen",
  "Entwicklung eines Zielbilds, das mit der Organisation mitwachsen kann."),
 ("Industrie","Prozess-Controlling und Kennzahlen",
  "Aufbau eines Kennzahlensystems, das Prozessleistung sichtbar und steuerbar macht."),
 ("Medizintechnik","Prozesslandschaft nach Reorganisation",
  "Neuordnung der Prozesslandschaft nach einer strukturellen Veränderung der Organisation."),
]
body = """
<section class="page-hero">
  <div class="shell grid">
    <div class="page-hero__text">
      <p class="breadcrumb"><a href="index.html">Startseite</a> <span>/</span> <span>Referenzen</span></p>
      <h1>Ausgewählte <em>Beratungsprojekte.</em></h1>
      <p class="lede">Alle Projekte sind anonymisiert dargestellt. Inhalte und Ergebnisse werden
      nur nach Freigabe veröffentlicht.</p>
    </div>
  </div>
</section>

<section class="band">
  <div class="shell grid">
    <div class="filters">
      <button class="chip" aria-pressed="true">Alle</button>
      <button class="chip" aria-pressed="false">Industrie</button>
      <button class="chip" aria-pressed="false">Technologie</button>
      <button class="chip" aria-pressed="false">Medizintechnik</button>
      <button class="chip" aria-pressed="false">Telekommunikation</button>
    </div>
"""
for branche, title, text in CASES:
    body += f"""    <a class="cs-card" href="referenz-detail.html">
      <span class="cs-card__meta">{branche}</span>
      <h3>{title}</h3><p>{text}</p>
      <span class="cs-card__more">Case Study lesen <span class="btn__arrow">&rarr;</span></span>
    </a>
"""
body += """  </div>
</section>"""
page("referenzen.html","Referenzen","Anonymisierte Case Studies aus Industrie, Technologie, Medizintechnik und Telekommunikation.","referenzen.html",body,"Referenzen · Übersicht")

# ===================================================================
# REFERENZ – Detailvorlage (Ausgangssituation / Herausforderung / Ansatz / Ergebnis)
# ===================================================================
body = """
<section class="page-hero">
  <div class="shell grid">
    <div class="page-hero__text">
      <p class="breadcrumb"><a href="index.html">Startseite</a> <span>/</span>
      <a href="referenzen.html">Referenzen</a> <span>/</span> <span>Case Study</span></p>
      <p class="eyebrow">Industrie</p>
      <h1>Konzernweite <em>Prozessarchitektur.</em></h1>
      <p class="lede">Eine gemeinsame Prozesslandkarte als Grundlage für Steuerung über
      mehrere Standorte hinweg.</p>
    </div>
  </div>
</section>

<section class="band">
  <div class="shell grid">
    <!-- PLATZHALTER: Eckdaten anonymisiert, vor Veröffentlichung freigeben lassen -->
    <dl class="facts">
      <div><dt>Branche</dt><dd>Industrie</dd></div>
      <div><dt>Organisation</dt><dd>Mehrere Standorte</dd></div>
      <div><dt>Rolle</dt><dd>Beratung &amp; Konzeption</dd></div>
      <div><dt>Zeitraum</dt><dd>Mehrere Monate</dd></div>
    </dl>

    <div class="article-body prose">
      <h2>Ausgangssituation</h2>
      <p>Die Prozesslandschaft war über Jahre an mehreren Standorten parallel gewachsen.
      Jeder Bereich dokumentierte eigenständig, in unterschiedlicher Tiefe und mit
      unterschiedlichen Begriffen. Eine gemeinsame Sicht auf die Kernprozesse existierte nicht.</p>

      <h2>Herausforderung</h2>
      <p>Für anstehende Vorhaben fehlte eine belastbare Grundlage: Weder war erkennbar, welche
      Prozesse standortübergreifend identisch liefen, noch wer für sie verantwortlich war.
      Entscheidungen wurden auf Annahmen statt auf Transparenz getroffen.</p>
      <blockquote>Ohne gemeinsames Prozessverständnis verhandelt jede Diskussion zuerst die
      Begriffe – und erst danach die Sache.</blockquote>

      <h2>Beratungsansatz</h2>
      <div class="step"><span class="step__no">01</span><div>
        <h3>Bestandsaufnahme</h3>
        <p>Erhebung der vorhandenen Dokumentation und Abgleich der tatsächlichen Abläufe
        über die Standorte hinweg.</p></div></div>
      <div class="step"><span class="step__no">02</span><div>
        <h3>Strukturmodell</h3>
        <p>Entwicklung einer einheitlichen Prozessarchitektur mit klaren Ebenen von der
        Prozesslandkarte bis zur Detailebene.</p></div></div>
      <div class="step"><span class="step__no">03</span><div>
        <h3>Verantwortlichkeiten</h3>
        <p>Zuordnung von Process Ownership je End-to-End-Prozess und Abstimmung der Rollen
        mit der Führungsebene.</p></div></div>
      <div class="step"><span class="step__no">04</span><div>
        <h3>Verankerung</h3>
        <p>Übergabe in die Linie mit Pflegeroutine, damit die Architektur nicht erneut
        auseinanderläuft.</p></div></div>

      <!-- PLATZHALTER: Ergebnisse bewusst qualitativ. Keine Zahlen ohne Freigabe. -->
      <div class="result">
        <h2>Ergebnis</h2>
        <ul>
          <li>Einheitliche, standortübergreifende Prozesslandkarte als gemeinsame Referenz</li>
          <li>Eindeutig zugeordnete Verantwortlichkeiten für die End-to-End-Prozesse</li>
          <li>Belastbare Grundlage für nachfolgende Digitalisierungsvorhaben</li>
          <li>Etablierte Routine zur Pflege der Architektur in der Linie</li>
        </ul>
      </div>

      <nav class="pager">
        <a href="referenz-detail.html">&larr; Governance und Process Ownership</a>
        <a href="referenz-detail.html">Prozessbasis für Automatisierung &rarr;</a>
      </nav>
    </div>
  </div>
</section>"""
page("referenz-detail.html","Konzernweite Prozessarchitektur","Anonymisierte Case Study: Aufbau einer standortübergreifenden Prozessarchitektur.","referenzen.html",body,"Referenzen · Detailvorlage")

# ===================================================================
# INSIGHTS – Übersicht
# ===================================================================
ARTICLES = [
 ("März 2026","Prozessarchitektur als Führungsinstrument","Executive Paper"),
 ("Februar 2026","Warum Process Ownership in der Praxis scheitert","Artikel"),
 ("Januar 2026","BPM Reality Check – Standortbestimmung in fünf Dimensionen","Framework · PDF"),
 ("Dezember 2025","Prozessmanagement ohne steuernde Wirkung","Artikel"),
 ("November 2025","Vom Dokumentieren zum Steuern","Executive Paper · PDF"),
]
body = """
<section class="page-hero">
  <div class="shell grid">
    <div class="page-hero__text">
      <p class="breadcrumb"><a href="index.html">Startseite</a> <span>/</span> <span>Insights</span></p>
      <h1>Fachartikel, Papers und <em>Frameworks.</em></h1>
      <p class="lede">Gedanken und Werkzeuge aus der Beratungspraxis – zum Lesen und zum Mitnehmen.</p>
    </div>
  </div>
</section>

<section class="band">
  <div class="shell grid">
    <!-- PLATZHALTER: Beispieltitel, noch keine echten Publikationen -->
    <article class="feature">
      <div>
        <p class="eyebrow">Executive Paper</p>
        <h2>Prozessarchitektur als <em>Führungsinstrument.</em></h2>
        <p class="lede" style="margin-bottom:var(--s-4)">Warum die Struktur der Prozesslandschaft
        eine Führungsentscheidung ist und nicht an die Methodenebene delegiert werden kann.</p>
        <a class="btn btn--primary" href="insight-artikel.html">Lesen <span class="btn__arrow">&rarr;</span></a>
      </div>
      <div class="feature__visual">
        <svg viewBox="0 0 400 300" aria-hidden="true">
          <g fill="none" stroke="#4A4C4A" stroke-width="1.2">
            <path d="M20 60 C 140 60, 120 150, 240 150 L 380 150"/>
            <path d="M20 120 C 160 120, 140 210, 240 210 L 380 210"/>
            <path d="M20 240 C 120 240, 180 90, 240 90 L 380 90"/>
          </g>
          <circle cx="240" cy="150" r="78" fill="none" stroke="#FFEE32" stroke-width="1.6"/>
        </svg>
      </div>
    </article>

    <div class="filters">
      <button class="chip" aria-pressed="true">Alle</button>
      <button class="chip" aria-pressed="false">Artikel</button>
      <button class="chip" aria-pressed="false">Executive Paper</button>
      <button class="chip" aria-pressed="false">Framework</button>
      <button class="chip" aria-pressed="false">Download</button>
    </div>
"""
for date, title, typ in ARTICLES:
    body += f"""    <a class="ins-row" href="insight-artikel.html">
      <span class="ins-row__date">{date}</span>
      <h3>{title}</h3>
      <span class="ins-row__type">{typ}</span>
      <span class="ins-row__arrow">&rarr;</span>
    </a>
"""
body += """  </div>
</section>"""
page("insights.html","Insights","Fachartikel, Executive Papers und BPM-Frameworks aus der Beratungspraxis.","insights.html",body,"Insights · Übersicht")

# ===================================================================
# INSIGHTS – Artikelvorlage
# ===================================================================
body = """
<section class="page-hero">
  <div class="shell grid">
    <div class="article-head">
      <p class="breadcrumb"><a href="index.html">Startseite</a> <span>/</span>
      <a href="insights.html">Insights</a> <span>/</span> <span>Executive Paper</span></p>
      <h1>Prozessarchitektur als <em>Führungsinstrument.</em></h1>
      <div class="article-meta" style="margin-top:var(--s-3)">
        <span>März 2026</span><span>Executive Paper</span><span>8 Minuten Lesezeit</span>
      </div>
    </div>
  </div>
</section>

<section class="band">
  <div class="shell grid">
    <div class="article-body prose">
      <!-- PLATZHALTER: Beispieltext zur Darstellung der Artikelvorlage -->
      <p><strong>Prozessarchitektur wird in vielen Organisationen als Methodenthema behandelt.
      Das ist der erste Fehler.</strong> Wer die Struktur der eigenen Prozesslandschaft festlegt,
      entscheidet darüber, worüber im Unternehmen überhaupt gesteuert werden kann.</p>

      <h2>Struktur ist eine Entscheidung, keine Dokumentation</h2>
      <p>Die Frage, welche Prozesse als End-to-End-Prozesse gelten, bestimmt, an welchen Stellen
      Verantwortung entsteht. Sie entscheidet darüber, welche Schnittstellen sichtbar werden und
      welche in der Organisation unsichtbar bleiben.</p>
      <blockquote>Eine Prozesslandkarte zeigt nicht, wie ein Unternehmen arbeitet.
      Sie zeigt, worüber es bereit ist zu sprechen.</blockquote>

      <h2>Drei Merkmale einer tragfähigen Architektur</h2>
      <ul>
        <li><strong>Eindeutigkeit:</strong> Jeder Prozess hat genau eine Verortung in der Struktur.</li>
        <li><strong>Anschlussfähigkeit:</strong> Die Ebenen passen zur Steuerungslogik der Organisation.</li>
        <li><strong>Pflegbarkeit:</strong> Die Struktur überlebt den Weggang einzelner Personen.</li>
      </ul>

      <h3>Was das für die Führungsebene bedeutet</h3>
      <p>Die Architekturentscheidung lässt sich nicht delegieren, ohne die Steuerungswirkung
      mit zu delegieren. Führung muss definieren, welche Wirkung Prozessmanagement entfalten soll –
      alles Weitere folgt daraus.</p>

      <div class="download">
        <div>
          <strong>Executive Paper als PDF</strong>
          <span>12 Seiten · 1,4 MB · kein Download-Formular</span>
        </div>
        <a class="btn btn--primary" href="#">PDF herunterladen <span class="btn__arrow">&darr;</span></a>
      </div>

      <div class="author-box">
        <div class="avatar"></div>
        <p><strong>Asja Wefelnberg</strong>
        Unabhängige Management Consultant für strategisches Business Process Management.
        <a href="ueber-mich.html" style="text-decoration:underline">Mehr über mich</a></p>
      </div>

      <nav class="pager">
        <a href="insight-artikel.html">&larr; Vom Dokumentieren zum Steuern</a>
        <a href="insight-artikel.html">Warum Process Ownership scheitert &rarr;</a>
      </nav>
    </div>
  </div>
</section>"""
page("insight-artikel.html","Prozessarchitektur als Führungsinstrument","Executive Paper über Prozessarchitektur als Führungsentscheidung.","insights.html",body,"Insights · Artikelvorlage")

# ===================================================================
# ÜBER MICH
# ===================================================================
body = """
<section class="page-hero">
  <div class="shell grid">
    <div class="page-hero__text">
      <p class="breadcrumb"><a href="index.html">Startseite</a> <span>/</span> <span>Über mich</span></p>
      <h1>Asja <em>Wefelnberg.</em></h1>
      <p class="lede">Unabhängige Management Consultant für strategisches Business Process
      Management – und strategische Sparringspartnerin für Organisationen in Veränderung.</p>
    </div>
  </div>
</section>

<section class="band">
  <div class="shell grid">
    <div class="about__photo"><div class="photo-ph"><span>Porträtfoto</span></div></div>
    <div class="about__text prose">
      <!-- PLATZHALTER: persönlicher Text von der Beraterin noch nicht final -->
      <p>Ich arbeite mit Organisationen, die ihre Prozesse nicht nur dokumentieren, sondern
      steuern wollen. Meine Arbeit beginnt selten bei einem Modell und fast immer bei der Frage,
      welche Wirkung Prozessmanagement im Unternehmen überhaupt entfalten soll.</p>
      <p>Aus dieser Frage leitet sich alles Weitere ab: die Architektur, die Verantwortlichkeiten
      und die Form der Steuerung. Was dabei entsteht, soll auch dann noch tragen, wenn die
      Beratung längst abgeschlossen ist.</p>
      <p>Ich berate unabhängig, ohne Werkzeugbindung und ohne Methodendogma.</p>
    </div>
  </div>
</section>

<section class="band band--quiet">
  <div class="shell grid">
    <div class="ex__head">
      <p class="eyebrow">Beratungsphilosophie</p>
      <h2 style="font-size:var(--step-4)">Drei <em>Grundsätze.</em></h2>
    </div>
    <div class="principle">
      <h3>Wirkung vor Vollständigkeit</h3>
      <p>Eine vollständig dokumentierte Prozesslandschaft ohne Steuerungswirkung ist teuer
      und folgenlos. Ich arbeite von der beabsichtigten Wirkung rückwärts.</p>
    </div>
    <div class="principle">
      <h3>Struktur vor Werkzeug</h3>
      <p>Werkzeuge lösen keine Strukturfragen. Erst wenn Architektur und Verantwortung geklärt
      sind, lohnt sich die Diskussion über Software.</p>
    </div>
    <div class="principle">
      <h3>Übergabe von Anfang an</h3>
      <p>Jede Lösung muss ohne externe Beratung weiterlebbar sein. Deshalb plane ich die
      Übergabe in die Linie nicht am Ende, sondern am Anfang.</p>
    </div>
  </div>
</section>

<section class="band">
  <div class="shell grid">
    <div class="ex__head">
      <p class="eyebrow">Beruflicher Hintergrund</p>
      <h2 style="font-size:var(--step-4)">Stationen.</h2>
    </div>
    <!-- PLATZHALTER: echte Stationen, Zeiträume und Rollen müssen von der
         Beraterin geliefert werden. Nichts hiervon ist belegt. -->
    <ul class="timeline">
      <li><span class="when">Heute</span><div>
        <h3>True Flow Strategy</h3>
        <p>Unabhängige Beratung für strategisches Business Process Management.</p></div></li>
      <li><span class="when">Zeitraum folgt</span><div>
        <h3>Station – Angabe folgt</h3>
        <p>Beschreibung der Rolle und Verantwortung wird von der Beraterin ergänzt.</p></div></li>
      <li><span class="when">Zeitraum folgt</span><div>
        <h3>Station – Angabe folgt</h3>
        <p>Beschreibung der Rolle und Verantwortung wird von der Beraterin ergänzt.</p></div></li>
      <li><span class="when">Ausbildung</span><div>
        <h3>Angabe folgt</h3>
        <p>Studium und fachliche Qualifikationen werden ergänzt.</p></div></li>
    </ul>
  </div>
</section>"""
page("ueber-mich.html","Über mich","Asja Wefelnberg – unabhängige Management Consultant für strategisches Business Process Management.","ueber-mich.html",body,"Über mich")

# ===================================================================
# KONTAKT
# ===================================================================
body = """
<section class="page-hero">
  <div class="shell grid">
    <div class="page-hero__text">
      <p class="breadcrumb"><a href="index.html">Startseite</a> <span>/</span> <span>Kontakt</span></p>
      <h1>What&rsquo;s your <em>next step?</em></h1>
      <p class="lede">Ein erstes Gespräch klärt meist schneller als ein Konzept, wo Ihre
      Prozesslandschaft wirklich steht.</p>
    </div>
  </div>
</section>

<section class="band">
  <div class="shell grid">
    <div class="contact__main">
      <!-- Bewusst kein Kontaktformular (Design.md, Abschnitt 6) -->
      <dl>
        <div class="contact-line">
          <dt>E-Mail</dt>
          <!-- PLATZHALTER: echte Adresse liegt bei Strato (Setup.md, Abschnitt 3) -->
          <dd><a href="mailto:kontakt@tf-strategy.de">kontakt@tf-strategy.de</a></dd>
        </div>
        <div class="contact-line">
          <dt>LinkedIn</dt>
          <dd><a href="#">Asja Wefelnberg</a></dd>
        </div>
        <div class="contact-line">
          <dt>Termin</dt>
          <!-- Verlinkt später direkt auf Calendly, kein Embed -->
          <dd><a href="#">Erstgespräch buchen</a></dd>
        </div>
      </dl>
      <div style="margin-top:var(--s-4);display:flex;gap:var(--s-2);flex-wrap:wrap">
        <a class="btn btn--primary" href="#">Erstgespräch vereinbaren <span class="btn__arrow">&rarr;</span></a>
        <a class="btn btn--ghost" href="mailto:kontakt@tf-strategy.de">E-Mail schreiben</a>
      </div>
    </div>

    <div class="contact__aside">
      <p class="eyebrow">Ablauf</p>
      <h2 style="font-size:var(--step-3);margin-bottom:var(--s-3)">Wie ein Erstgespräch läuft.</h2>
      <ul class="howto">
        <li><div><h3 style="font-size:var(--step-1)">Termin wählen</h3>
          <p style="margin:0;color:var(--graphite);font-size:var(--step-0)">
          30 Minuten, per Video oder Telefon – ohne Vorbereitung Ihrerseits.</p></div></li>
        <li><div><h3 style="font-size:var(--step-1)">Situation schildern</h3>
          <p style="margin:0;color:var(--graphite);font-size:var(--step-0)">
          Sie beschreiben, woran es hakt. Ich ordne ein, was ich dazu aus der Praxis kenne.</p></div></li>
        <li><div><h3 style="font-size:var(--step-1)">Einschätzung erhalten</h3>
          <p style="margin:0;color:var(--graphite);font-size:var(--step-0)">
          Sie bekommen eine ehrliche Einschätzung – auch dann, wenn Beratung nicht der
          nächste sinnvolle Schritt ist.</p></div></li>
      </ul>
    </div>
  </div>
</section>"""
page("kontakt.html","Kontakt","Kontakt zu True Flow Strategy – per E-Mail, LinkedIn oder direkt als Erstgespräch.","kontakt.html",body,"Kontakt")

# ===================================================================
# STARTSEITE
# ===================================================================
body = """
<section class="hero">
  <div class="shell grid">
    <div class="hero__text">
      <p class="eyebrow">Strategisches Prozessmanagement</p>
      <h1>Turning complexity into <em class="mark">clarity.</em></h1>
      <p class="hero__sub">Strategisches Prozessmanagement für Organisationen im Wachstum und in Transformation.</p>
      <p class="hero__body">Ich unterstütze Unternehmen dabei, ihre Prozesslandschaften zu strukturieren,
      steuerbar zu machen und als wirksames Fundament für Wachstum und Transformation zu etablieren.</p>
      <div class="hero__ctas">
        <a class="btn btn--primary" href="leistungen.html">Zusammenarbeit entdecken <span class="btn__arrow">&rarr;</span></a>
        <a class="btn btn--ghost" href="ueber-mich.html">Mehr über meinen Ansatz</a>
      </div>
    </div>
    <div class="hero__visual">
      <svg class="flowline" viewBox="0 0 420 300" role="img" aria-label="Verschlungene Linien ordnen sich zu parallelen Bahnen">
        <circle cx="262" cy="150" r="98"/>
        <path d="M8 40 C 70 112, 40 18, 110 90 S 190 132, 262 86 L 412 86"/>
        <path d="M8 90 C 90 28, 60 150, 140 120 S 200 90, 262 116 L 412 116"/>
        <path class="accent" d="M8 140 C 60 196, 120 66, 168 150 S 220 165, 262 146 L 412 146"/>
        <path d="M8 193 C 100 140, 50 244, 150 188 S 210 188, 262 176 L 412 176"/>
        <path d="M8 245 C 80 282, 110 169, 180 229 S 220 221, 262 206 L 412 206"/>
        <path d="M8 285 C 120 234, 90 300, 200 259 S 230 246, 262 236 L 412 236"/>
      </svg>
    </div>
  </div>
</section>

<section class="band band--quiet">
  <div class="shell grid">
    <div class="ch__head">
      <p class="eyebrow">The Challenge</p>
      <h2>Viele Prozesse.<br><em>Wenig Orientierung.</em></h2>
      <p class="lede">Prozesslandschaften wachsen mit der Organisation – ihre Steuerbarkeit wächst selten mit.</p>
    </div>
    <ul class="ch__list">
      <li><span class="idx">01</span><span class="txt">Historisch gewachsene Prozesslandschaften</span></li>
      <li><span class="idx">02</span><span class="txt">Fehlende End-to-End-Transparenz</span></li>
      <li><span class="idx">03</span><span class="txt">Unklare Verantwortlichkeiten</span></li>
      <li><span class="idx">04</span><span class="txt">Prozessmanagement ohne steuernde Wirkung</span></li>
      <li><span class="idx">05</span><span class="txt">Fehlende Grundlagen für Transformation und Automatisierung</span></li>
    </ul>
  </div>
</section>

<section class="impact">
  <div class="shell impact__inner">
    <span class="impact__label">Experience &amp; Impact</span>
    <dl><dt>15+</dt><dd>beratene Organisationen</dd></dl>
    <dl><dt>200+</dt><dd>strukturierte Prozesse</dd></dl>
    <dl><dt>6+</dt><dd>Jahre Beratungserfahrung</dd></dl>
  </div>
</section>

<section class="band">
  <div class="shell grid">
    <div class="ex__head">
      <p class="eyebrow">Expertise</p>
      <h2>Vier Felder, in denen Prozessarbeit <em>strategisch wirksam</em> wird.</h2>
    </div>
    <a class="field" href="leistungen.html"><span class="field__no">01</span><span>
      <h3>BPM Strategy &amp; Architecture</h3>
      <p>Tragfähige Prozessarchitektur und eine BPM-Strategie, die sich an Geschäftszielen ausrichtet statt an Werkzeugen.</p>
    </span></a>
    <a class="field" href="leistungen.html"><span class="field__no">02</span><span>
      <h3>Governance &amp; Process Ownership</h3>
      <p>Klare Rollen und Entscheidungswege, damit Prozessmanagement verbindlich wird und nicht als Dokumentation endet.</p>
    </span></a>
    <a class="field" href="leistungen.html"><span class="field__no">03</span><span>
      <h3>Process-led Transformation</h3>
      <p>Transformation vom Prozess her denken – als Grundlage für Digitalisierung, Automatisierung und Reorganisation.</p>
    </span></a>
    <a class="field" href="leistungen.html"><span class="field__no">04</span><span>
      <h3>Process Excellence &amp; Optimization</h3>
      <p>Prozesse messbar verbessern: Transparenz schaffen, Engstellen lösen, Wirksamkeit nachweisen.</p>
    </span></a>
  </div>
</section>

<section class="band band--quiet">
  <div class="shell grid">
    <div class="cs__head">
      <p class="eyebrow">Selected Case Studies</p>
      <h2>Ausgewählte <em>Beratungsprojekte.</em></h2>
    </div>
    <div class="cs__all"><a class="btn btn--ghost" href="referenzen.html">Alle</a></div>
    <!-- PLATZHALTER: anonymisierte Beispiele, keine realen Projektergebnisse -->
    <a class="cs-card" href="referenz-detail.html">
      <span class="cs-card__meta">Industrie</span>
      <h3>Konzernweite Prozessarchitektur</h3>
      <p>Aufbau einer End-to-End-Prozesslandkarte als gemeinsame Grundlage für mehrere Standorte.</p>
      <span class="cs-card__more">Case Study lesen <span class="btn__arrow">&rarr;</span></span>
    </a>
    <a class="cs-card" href="referenz-detail.html">
      <span class="cs-card__meta">Medizintechnik</span>
      <h3>Governance und Process Ownership</h3>
      <p>Einführung eines Rollenmodells mit verbindlichen Verantwortlichkeiten im regulierten Umfeld.</p>
      <span class="cs-card__more">Case Study lesen <span class="btn__arrow">&rarr;</span></span>
    </a>
    <a class="cs-card" href="referenz-detail.html">
      <span class="cs-card__meta">Telekommunikation</span>
      <h3>Prozessbasis für Automatisierung</h3>
      <p>Strukturierung der Kernprozesse als belastbare Grundlage für nachgelagerte Automatisierung.</p>
      <span class="cs-card__more">Case Study lesen <span class="btn__arrow">&rarr;</span></span>
    </a>
  </div>
</section>

<section class="band band--graphite">
  <div class="shell grid">
    <div class="ins__head">
      <p class="eyebrow">Insights</p>
      <h2>Fachartikel, Papers und <em>Frameworks.</em></h2>
    </div>
    <div class="ins__all"><a class="btn btn--onDark" href="insights.html">Alle</a></div>
    <a class="ins-row" href="insight-artikel.html">
      <span class="ins-row__date">März 2026</span>
      <h3>Prozessarchitektur als Führungsinstrument</h3>
      <span class="ins-row__type">Executive Paper</span>
      <span class="ins-row__arrow">&rarr;</span>
    </a>
    <a class="ins-row" href="insight-artikel.html">
      <span class="ins-row__date">Februar 2026</span>
      <h3>Warum Process Ownership in der Praxis scheitert</h3>
      <span class="ins-row__type">Artikel</span>
      <span class="ins-row__arrow">&rarr;</span>
    </a>
    <a class="ins-row" href="insight-artikel.html">
      <span class="ins-row__date">Januar 2026</span>
      <h3>BPM Reality Check – Standortbestimmung in fünf Dimensionen</h3>
      <span class="ins-row__type">Framework · PDF</span>
      <span class="ins-row__arrow">&rarr;</span>
    </a>
  </div>
</section>

<section class="about">
  <div class="shell grid">
    <div class="about__photo"><div class="photo-ph"><span>Porträtfoto</span></div></div>
    <div class="about__text">
      <p class="eyebrow">Über mich</p>
      <h2>Asja Wefelnberg</h2>
      <p>Unabhängige Management Consultant mit Fokus auf strategisches Business Process Management.
      Ich arbeite als strategische Sparringspartnerin für Organisationen, die ihre Prozesse nicht nur
      dokumentieren, sondern steuern wollen.</p>
      <a class="btn btn--ghost" href="ueber-mich.html">Mehr über meinen Ansatz <span class="btn__arrow">&rarr;</span></a>
    </div>
  </div>
</section>"""
page("index.html","Strategisches Prozessmanagement","Unabhängige Beratung für strategisches Business Process Management, Prozessarchitektur und Governance.","index.html",body,"Startseite")
