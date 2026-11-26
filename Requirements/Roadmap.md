# Umsetzungsplan – True Flow Strategy

Stand: 2026-11-26. Grundlage: @Project.md, @Design.md, @Setup.md.

Reihenfolge-Logik: Erst die Stilfrage per Prototyp klären (Phase 0.5), dann sichtbares Ergebnis
(Designsystem + Startseite), dann Infrastruktur
inklusive Staging – damit die Beraterin den Prototyp im echten Browser auf einer URL prüfen kann
und nicht per Screenshot. Die Produktions-DNS-Umstellung ist bewusst der letzte Schritt.

---

## Phase 0 – Zulieferungen und Konten

- [ ] 0.1 Logo als **Vektordatei** (SVG bevorzugt, sonst AI/EPS/PDF) – liegt bisher nur als JPEG mit eingebranntem Hintergrund vor
- [ ] 0.1b Name der im Logo verwendeten Schrift erfragen (für den exakten Nachbau der Wortmarke)
- [ ] 0.2 Porträtfoto in hoher Auflösung erhalten (mind. 2000 px Breite, möglichst freigestellt oder mit ruhigem Hintergrund)
- [ ] 0.4 Geschäftliche E-Mail-Adresse bestätigen (Postfach liegt bei Strato)
- [ ] 0.5 Impressumsdaten anfordern: Anschrift, USt-IdNr. oder Steuernummer, Berufsbezeichnung, Verantwortlicher nach § 5 DDG
- [ ] 0.6 GitHub-Account der Beraterin anlegen bzw. erfragen (für CMS-Login)
- [ ] 0.7 Zugang zur Strato-DNS-Verwaltung sicherstellen
- [ ] 0.8 Hetzner-Cloud-Projekt anlegen, SSH-Key hinterlegen

**Parallel startbar:** Phase 1 braucht nur 0.8 nicht. Fehlende Assets werden als markierte
Platzhalter gebaut; nichts davon blockiert den Entwicklungsstart.

---

## Phase 0.5 – Design-Prototyp (vorgezogen, erledigt)

Zweck: Die Stilfrage vor dem Tooling klären, weil sie das größte subjektive Risiko trägt.
Umsetzung als eigenständige HTML-Dateien ohne Repo, Build oder Server.

- [x] 0.5.1 Zwei gegensätzliche Design-Richtungen gebaut – @../Prototypes/
      Variante A „Editorial Calm“, Variante B „Bold Contrast“
- [x] 0.5.2 Gezeigte Sections: Hero, The Challenge, Expertise, Experience & Impact, Closing CTA
- [x] 0.5.3 Echte CD-Farben und echter Font-Stack, CSS Custom Properties als Token-Vorlage
- [x] 0.5.4 Runde 2 nach Feedback: Variante C „Calm / Sans“ und D „Calm / Serif“ –
      Aufbau von A, dunkler Header und Wortmarke von B, Soft Lilac als Fläche entfernt
- [x] 0.5.5 Entscheidung: **Variante D (Serif-Headlines)**
- [x] 0.5.7 Vollständige Startseite kompakt gebaut – `variante-d-komplett.html`.
      Neue Anforderung: keine Endlos-Scrollseite. Maßnahmen siehe @Setup.md, Abschnitt 5a
- [x] 0.5.8 Klickbarer Prototyp aller Seiten unter @../Prototypes/seiten/ –
      gemeinsames `style.css` als Designsystem-Vorlage, Seiten per `_generate.py` erzeugt.
      Enthält: Startseite, Leistungen, Referenzen, Insights, Über mich, Kontakt.
      Damit sind Phase 2 und Phase 5 inhaltlich vorweggenommen – in Astro bleibt die
      Überführung in Layout, Komponenten und Content Collections.
- [x] 0.5.9 **Content V1.0 aus @Design.md vollständig eingearbeitet.** Geänderte Festlegungen
      siehe @Setup.md, Abschnitt 5b. Wegfall: Calendly, Referenz-Detailseiten, Filter.
      Neu: Sektion „Mein Beratungsansatz – Beyond processes.“ mit Fünf-Dimensionen-Grafik,
      Möglichkeiten der Zusammenarbeit, Methoden und Technologien, echte Vita und Qualifikationen.
- [ ] 0.5.6 Gewählte Tokens und Komponentengrenzen nach `src/styles/tokens.css` übernehmen

### Erkenntnisse aus dem Logo (`Assets/Logo.jpeg`)

Gemessene Werte: Hintergrund `#323532` = Graphite, Ring `#FFEE33` = Bright Yellow,
Schrift `#F6EEFC` = Soft Lilac. Die CD-Palette stammt also direkt aus dem Logo.

- **Soft Lilac** wird nicht mehr als Sektionsfläche verwendet, sondern als Textton auf
  dunklen Flächen – genau die Rolle, die es im Logo hat. Ersatz für helle Bänder:
  abgeleitetes Neutral `#F3F3F1`.
- **Das Logo ist eine Serif**, das Briefing nennt nur Sans-Schriften. Diese Spannung ist
  die Kernfrage zwischen C und D.
- **Offen: Vektordatei und Originalschrift.** Die JPEG hat einen eingebrannten dunklen
  Hintergrund, ist nicht transparent und nicht skalierbar – im Header unbrauchbar.
  Die Wortmarke ist deshalb typografisch nachgebaut (Playfair Display als Annäherung).
  Benötigt wird entweder ein SVG oder der Name der Originalschrift.

**Nicht verworfen:** Farbwerte, Typo-Skala, Spacing-Rhythmus, Section-Abfolge und die
Liniengrafiken gehen direkt in Phase 1 und 2 über. Nur das HTML-Gerüst selbst ist Wegwerfarbeit.

---

## Phase 1 – Projektfundament

- [ ] 1.1 Privates GitHub-Repo `tf-strategy` anlegen, `main` als Default
- [ ] 1.2 Astro-Projekt initialisieren (`npm create astro@latest`), TypeScript strict
- [ ] 1.3 Tooling: Prettier, ESLint, `.editorconfig`, Node-Version in `.nvmrc`
- [ ] 1.4 Verzeichnisstruktur festlegen
      `src/components`, `src/layouts`, `src/pages`, `src/content`, `src/styles`, `src/assets`
- [ ] 1.5 Design Tokens zentral definieren (`src/styles/tokens.css`): die sieben CD-Farben,
      Typo-Skala, Spacing-Skala, Breakpoints, Radien, Shadows, Transition-Timings
- [ ] 1.6 Schriften lokal einbinden: Space Grotesk (Headlines), Inter (Fließtext),
      als `woff2`, Latin-Subset, `font-display: swap`, Preload der kritischen Schnitte
- [ ] 1.7 i18n-Vorbereitung: Routing und Content-Pfade so strukturieren, dass `/en` später
      ohne Umbau ergänzbar ist (Astro-i18n-Config vorhanden, aber nur `de` aktiv)
- [ ] 1.8 Layout-Shell: `BaseLayout` mit `<head>`-Verwaltung (Titel, Meta-Description, Canonical, OG)
- [ ] 1.9 Header mit Navigation (Leistungen, Referenzen, Insights, Über mich) + gelber Kontakt-Button,
      mobil als Hamburger-Menü; Footer mit Impressum/Datenschutz/LinkedIn
- [ ] 1.10 `README.md`: lokale Entwicklung, Build, Deploy, Content-Pflege

**Ergebnis:** Lauffähiges Projekt, Designsystem-Basis, Header/Footer auf allen Breakpoints.

---

## Phase 2 – Designsystem und Startseiten-Prototyp

- [ ] 2.1 Komponentenbibliothek: Button (primär/sekundär), Section-Wrapper mit Hintergrundvarianten
      (weiß / Carbon Black / Soft Lilac), Headline-Komponenten, Eyebrow-Label, Karte, Kennzahl, Link mit Hover
- [ ] 2.2 Abstrakte Liniengrafiken als SVG-Komponenten entwerfen (Flow, Struktur, Transformation) –
      inline, animierbar, theme-fähig
- [ ] 2.3 Section 1 Hero: Headline "Turning complexity into clarity.", Subheadline, Fließtext,
      zwei CTAs, grafisches Element Komplexität → Klarheit
- [ ] 2.4 Section 2 The Challenge: "Viele Prozesse. Wenig Orientierung." mit fünf Herausforderungen
- [ ] 2.5 Section 3 Expertise: vier Beratungsfelder (01–04), je Kurzbeschreibung + Link auf /leistungen
- [ ] 2.6 Section 4 Experience & Impact: Kennzahlen 15+ / 200+ / 6+ typografisch gesetzt
- [ ] 2.7 Section 5 Selected Case Studies: Vorschau, anonymisierte Platzhalter
- [ ] 2.8 Section 6 Insights: Fachmagazin-Anmutung, Platzhalter-Artikel
- [ ] 2.9 Section 7 About: Kurzvorstellung, Porträt bzw. Platzhalter
- [ ] 2.10 Section 8 Contact: "What's your next step?" + Calendly-CTA
- [ ] 2.11 Subtile Hover-Effekte und Scroll-Animationen, `prefers-reduced-motion` respektieren
- [ ] 2.12 Responsiv-Durchgang: 360 / 768 / 1024 / 1440 / 1920 px

**Ergebnis:** Visuell fertige Startseite als Referenz für alle weiteren Seiten.

---

## Phase 3 – Infrastruktur und Staging

- [ ] 3.1 Hetzner Cloud Server erstellen (CX22, Ubuntu 24.04 LTS, Standort Nürnberg/Falkenstein)
- [ ] 3.2 Server härten: SSH nur per Key, Root-Login aus, Deploy-User ohne Root,
      UFW auf 22/80/443, `unattended-upgrades`, `fail2ban`
- [ ] 3.3 Docker und Docker Compose installieren
- [ ] 3.4 Verzeichnisse `/srv/tfs/prod` und `/srv/tfs/staging` für die statischen Builds
- [ ] 3.5 `docker-compose.yml`: Caddy als einziger öffentlicher Dienst, beide Verzeichnisse als Volumes
- [ ] 3.6 `Caddyfile`:
      `tf-strategy.de` → prod, `www` → 301-Redirect,
      `staging.tf-strategy.de` → staging mit Basic Auth und `X-Robots-Tag: noindex`,
      Security-Header (HSTS, CSP, Referrer-Policy, X-Content-Type-Options), Brotli/Gzip
- [ ] 3.7 Bei Strato **nur** einen A-Record `staging` auf die Server-IP setzen –
      Produktion und MX bleiben unberührt, damit ist das Staging risikofrei live
- [ ] 3.8 TLS-Zertifikate automatisch über Caddy prüfen
- [ ] 3.9 GitHub Actions `deploy-staging.yml`: Push auf `staging` → Build → `rsync` nach `/srv/tfs/staging`
- [ ] 3.10 GitHub Actions `deploy-prod.yml`: Push auf `main` → Build → `rsync` nach `/srv/tfs/prod`
- [ ] 3.11 Deploy-SSH-Key als GitHub Secret, Zugriff auf den Deploy-User beschränken
- [ ] 3.12 Hetzner-Snapshots bzw. Backup aktivieren

**Review-Gate 1:** Beraterin prüft die Startseite auf `staging.tf-strategy.de`.
Design-Feedback einarbeiten, bevor sieben weitere Seiten entstehen.

---

## Phase 4 – Content-Architektur

- [ ] 4.1 Astro Content Collections mit Zod-Schemas definieren:
      `pages` (Seitentexte), `services`, `caseStudies`, `insights`
- [ ] 4.2 Case-Study-Schema nach Vorlage: Ausgangssituation, Herausforderung, Beratungsansatz,
      Ergebnis, Branche, Jahr, Anonymisierungsgrad
- [ ] 4.3 Insights-Schema: Titel, Typ (Artikel/Whitepaper/Framework), Datum, Teaser, Body, optionales PDF
- [ ] 4.4 Alle Startseiten-Texte aus Phase 2 in Content-Dateien auslagern – kein Text bleibt hart im Code
- [ ] 4.5 Platzhalterinhalte anlegen: 4 Leistungen, 3–4 anonymisierte Case Studies, 2–3 Insights.
      Als Platzhalter im Quellcode kennzeichnen, keine erfundenen Kundennamen oder Ergebniszahlen
- [ ] 4.6 Bild- und PDF-Handling: `astro:assets` für Bilder, `public/downloads/` für PDFs

---

## Phase 5 – Unterseiten

- [ ] 5.1 `/leistungen`: Vertiefung der vier Beratungsfelder plus modulare Angebote
      (BPM Reality Check, BPM Quickstart, BPM Scale-up, Strengthening Process Ownership)
- [ ] 5.2 `/referenzen`: Übersicht plus wiederverwendbare Detailseiten-Vorlage `/referenzen/[slug]`
- [ ] 5.3 `/insights`: Übersicht plus Artikelvorlage `/insights/[slug]`, PDF-Download-Funktion
- [ ] 5.4 `/ueber-mich`: Profil, Hintergrund, Beratungsphilosophie, Arbeitsweise
- [ ] 5.5 `/kontakt`: E-Mail, LinkedIn, Calendly-Button – kein Formular
- [ ] 5.6 `/impressum` und `/datenschutz` als Gerüst mit markierten Platzhaltern
- [ ] 5.7 404-Seite im Designsystem
- [ ] 5.8 Individuelle Titel und Meta-Descriptions je Seite

---

## Phase 6 – CMS-Anbindung

- [ ] 6.1 Sveltia CMS unter `/admin` einbinden (`index.html` + `config.yml`)
- [ ] 6.2 GitHub OAuth App anlegen; **OAuth-Relay als kleinen Container auf dem eigenen VPS**
      betreiben (`auth.tf-strategy.de`), um ohne Cloudflare-Abhängigkeit auszukommen
- [ ] 6.3 Collections konfigurieren: Seitentexte, Case Studies, Insights.
      **Feste, typisierte Felder statt freier Blöcke** – das Layout darf nicht brechen können
- [ ] 6.4 Feldbeschriftungen und Hilfetexte auf Deutsch, Pflichtfelder und Zeichenlängen begrenzen
- [ ] 6.5 Medien-Upload nach `src/assets/uploads/` mit automatischer Bildoptimierung im Build
- [ ] 6.6 **Publishing-Workflow:** CMS committet auf `staging` → Auto-Deploy auf die Staging-URL.
      Veröffentlichen über einen `workflow_dispatch`-Button "Live stellen" in GitHub Actions,
      der `staging` nach `main` merged. Sie sieht also immer erst die Vorschau und drückt dann
      bewusst auf Live – ohne Pull Requests und ohne dich als Nadelöhr
- [ ] 6.7 `/admin` und `auth`-Endpoint von Suchmaschinen ausschließen
- [ ] 6.8 Beraterin als Collaborator mit Schreibrechten einladen

**Review-Gate 2:** Beraterin bearbeitet testweise einen Text und veröffentlicht ihn selbst.
Erst wenn das ohne Hilfe funktioniert, ist der Kernwunsch aus @Project.md erfüllt.

---

## Phase 7 – Rechtstexte und Compliance

- [ ] 7.1 Impressum mit echten Daten aus 0.5 füllen
- [ ] 7.2 Datenschutzerklärung: Hetzner als Auftragsverarbeiter, Server-Logs und Speicherdauer,
      Calendly-Verlinkung als Hinweis auf externen Anbieter, lokale Schriften, kein Tracking
- [ ] 7.3 Prüfen, dass kein externer Request im Frontend stattfindet (Netzwerk-Tab leer außer eigener Domain)
- [ ] 7.4 Rechtstexte durch die Beraterin freigeben lassen – kein Cookie-Banner nötig,
      weil keine Cookies gesetzt werden

---

## Phase 8 – Qualitätssicherung

- [ ] 8.1 Kontrastprüfung. **Achtung:** Signature Yellow `#FFD300` auf Weiß erreicht nur rund 1,4:1
      und ist damit als Textfarbe auf hellem Grund unbrauchbar. Gelb nur für Flächen, Linien und
      Buttons mit dunkler Schrift einsetzen – Carbon Black auf Gelb liegt bei etwa 11:1
- [ ] 8.2 Tastaturnavigation, sichtbare Focus-States, ARIA-Labels, Alt-Texte, Skip-Link
- [ ] 8.3 Semantisches HTML, saubere Heading-Hierarchie je Seite
- [ ] 8.4 Lighthouse auf allen Seiten, Ziel ≥ 95 in allen vier Kategorien
- [ ] 8.5 Sitemap (`@astrojs/sitemap`), `robots.txt`, strukturierte Daten (`ProfessionalService`, `Person`)
- [ ] 8.6 OG-Bilder pro Seitentyp, Social-Preview in LinkedIn testen
- [ ] 8.7 Cross-Browser: Safari, Chrome, Firefox, iOS Safari, Android Chrome
- [ ] 8.8 Alle Links und PDF-Downloads prüfen, Calendly-Link testen
- [ ] 8.9 Platzhalter-Inventur: jede `TODO`-Markierung bewusst bewerten

---

## Phase 9 – Go-Live

- [ ] 9.1 TTL der DNS-Records bei Strato vorab auf 300 Sekunden senken (ca. 24 h vorher)
- [ ] 9.2 Prüfen, ob die Domain bei Strato an ein Hosting-Paket gebunden ist.
      Falls ja, muss sie auf externe Nutzung umgestellt werden, bevor ein eigener A-Record greift –
      **dieser Schritt überrascht gern und kostet Zeit**
- [ ] 9.3 A-Record `@` und `www` auf die Hetzner-IP setzen. **MX-, SPF-, DKIM- und
      Autodiscover-Einträge unverändert lassen**, Nameserver bei Strato belassen
- [ ] 9.4 TLS-Ausstellung für Produktion durch Caddy verifizieren
- [ ] 9.5 Nach der Umstellung Mailversand und -empfang testen
- [ ] 9.6 Produktions-Deploy, Smoke-Test aller Seiten, `noindex` auf Produktion entfernen
      und auf Staging bestätigen
- [ ] 9.7 Google Search Console einrichten, Sitemap einreichen
- [ ] 9.8 TTL wieder erhöhen

---

## Phase 10 – Übergabe und Betrieb

- [ ] 10.1 Kurzanleitung für die Beraterin: Login, Text ändern, Case Study anlegen,
      Artikel veröffentlichen, Live stellen
- [ ] 10.2 Gemeinsame Einweisung, einmal alles mit ihr durchklicken
- [ ] 10.3 Wartungsabsprache: wer macht Ubuntu- und Docker-Updates, in welchem Rhythmus
- [ ] 10.4 Backup-Konzept dokumentieren. Weil das CMS Inhalte und Medien ins Git-Repo committet,
      ist das Repo die eigentliche Datensicherung – der Server ist jederzeit neu aufsetzbar
- [ ] 10.5 Monitoring: einfacher Uptime-Check und TLS-Ablauf-Warnung
- [ ] 10.6 Backlog für Phase 2 der Website festhalten: BPM Quickstart, digitale Produkte,
      Online-Kurse, Self-Assessment, englische Sprachversion

---

## Kritischer Pfad

```
0.8 ──► Phase 1 ──► Phase 2 ──► Phase 3 ──► [Gate 1]
                                              │
                        Phase 4 ──► Phase 5 ──┤
                                              │
                        Phase 6 ──► [Gate 2] ─┤
                                              │
   0.5 ──► Phase 7 ──► Phase 8 ──► Phase 9 ──► Phase 10
```

Alles außer **0.5 (Impressumsdaten)** und **9.2/9.3 (DNS bei Strato)** liegt in deiner Hand.
Diese beiden Punkte sind die realistischen Verzögerungsrisiken.
