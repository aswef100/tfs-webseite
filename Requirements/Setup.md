# Setup-Entscheidungen – True Flow Strategy

Stand: 2026-11-26. Ergänzt @Project.md und @Design.md.
Diese Datei ist die verbindliche Grundlage für das MVP.
Der konkrete Umsetzungsplan steht in @Roadmap.md.

## 1. Technischer Stack

| Bereich | Entscheidung |
|---|---|
| Framework | Astro (statischer Build, Content Collections) |
| Typografie | Playfair Display (Headlines, aus dem Logo abgeleitet) + Inter (Fließtext) + Space Grotesk (Zahlen, Labels, Mikrotypografie), alle lokal gehostet |
| Sprache | Deutsch; Routing und Content-Struktur i18n-ready für späteres `/en` |
| Repo | Privates GitHub-Repo |
| CI/CD | GitHub Actions: Build → Deploy auf Hetzner VPS |
| Hosting | Hetzner Cloud VPS (Ubuntu), Docker Compose |
| Webserver | Caddy im Container, automatisches TLS |
| Analytics | keins im MVP, kein Consent-Banner nötig |

## 2. Content-Pflege

Git-basiertes CMS mit Web-UI (Sveltia CMS) unter `/admin`, Login über GitHub OAuth.
Änderungen werden als Markdown ins Repo committet, danach läuft automatisch der Rebuild.

Von der Beraterin editierbar:
- Seitentexte (Headlines, Sub- und Fließtexte) – als **feste Felder**, nicht als freie Blöcke, damit das Layout nicht brechen kann
- Case Studies (Vorlage: Ausgangssituation / Herausforderung / Beratungsansatz / Ergebnis)
- Insights-Artikel inkl. PDF-Upload

Nicht im CMS: SEO-/Meta-Angaben, Navigation, Design Tokens. Diese bleiben im Code.

## 3. Domain, DNS und E-Mail

Domain `tf-strategy.de` und Postfach liegen bereits bei **Strato** und bleiben dort.

- **Mail bleibt vollständig bei Strato.** Die MX-, SPF-, DKIM- und Autodiscover-Einträge werden
  nicht angetastet.
- **Nur die A-/AAAA-Records** von `@`, `www` und `staging` werden auf den Hetzner-VPS gezeigt.
- **Nameserver bleiben bei Strato.** Ein Wechsel der Nameserver auf Hetzner würde das Postfach
  mitreißen, weil die MX-Einträge dann neu angelegt werden müssten – unnötiges Risiko.

## 4. Umgebungen

- Produktion: `tf-strategy.de` (+ `www` als Redirect)
- Staging: `staging.tf-strategy.de`, Basic Auth, `noindex` – Freigabe durch die Beraterin vor dem Live-Gang
- Beide Umgebungen als Container auf demselben VPS

## 5. Kontakt

Geändert durch Content V1.0 (@Design.md, Abschnitt 06):

- Kontaktseite: E-Mail `asja.wefelnberg@tf-strategy.de`, LinkedIn, Standort Köln
- Primär-CTA: **"E-Mail schreiben"** als `mailto`-Link
- **Kein Kontaktformular und kein Terminbuchungssystem.** Die frühere Entscheidung für einen
  Calendly-Button ist damit hinfällig – Calendly ist aus dem Prototyp entfernt.
  Folge: kein externer Drittanbieter, kein Hinweis darauf in der Datenschutzerklärung nötig.

## 5a. Abweichungen vom Design-Briefing

Drei bewusste Abweichungen von @Design.md, jeweils mit Begründung:

1. **Serif statt reiner Sans.** Das Briefing nennt Manrope, Space Grotesk oder Inter.
   Das Logo ist jedoch eine ausgeprägte Serif. Headlines laufen deshalb in Playfair Display
   (Annäherung an die Logoschrift), Fließtext in Inter, Zahlen und Labels in Space Grotesk.
   Entschieden anhand von Prototyp-Variante D.
2. **Soft Lilac nicht als Sektionsfläche.** `#F6EEFD` ist die Schriftfarbe des Logos und wird
   genau so eingesetzt: als Textton auf dunklen Flächen. Helle Bänder nutzen stattdessen das
   abgeleitete Neutral `#F3F3F1`.
3. **Kompakte Startseite statt acht voller Sektionen.** Das Briefing listet die Sections
   untereinander. Umgesetzt werden alle Inhalte, aber verdichtet:
   Kennzahlen als schmales Band, Beratungsschwerpunkte im 2×2-Raster, Ausgangssituationen
   zweispaltig, Kontakt als Abschlussband. Anforderung: keine Endlos-Scrollseite.
   Deckt sich mit Content V1.0: "Keine übermäßig langen Textblöcke auf der Startseite."

## 5b. Durch Content V1.0 geänderte Festlegungen

| Thema | Vorher | Jetzt |
|---|---|---|
| Terminbuchung | Calendly-Button als Primär-CTA | entfällt, `mailto` als Primär-CTA |
| E-Mail | noch offen | `asja.wefelnberg@tf-strategy.de` |
| Referenzen | Übersicht + Detailseiten | nur Übersicht mit fünf Projekten; Detailvorlage bleibt unverlinkt erhalten |
| Insights | Übersicht + Artikel + Filter | nur Übersicht; Entwürfe nicht öffentlich, keine Filter bis genug Inhalte da sind |
| Filter Referenzen | Branchen-Chips | entfernt, bei fünf Projekten unnötig |
| Beratungsfelder | englische Titel | deutsche Titel laut V1.0 |
| Sichtbarkeit | – | Website bis auf Weiteres als nicht öffentlicher Entwicklungsprototyp, `noindex, nofollow` |


## 6. Vorgehen

1. Designsystem (Tokens, Typografie, Komponentenbasis) + vollständige Startseite als Prototyp
2. Abstimmung mit der Beraterin
3. Restliche Seiten mit markierten Platzhalterinhalten
4. CMS-Anbindung
5. Deployment-Setup und Staging
6. Go-Live nach Lieferung der Rechtstexte

## 7. Content-Status

Referenzen und Insights starten mit **klar markierten Platzhaltern**.
Keine erfundenen Kundennamen, Testimonials oder Ergebniszahlen.
Echter Content kommt später über das CMS.

## 8. Offene Punkte (Zulieferung Beraterin)

| # | Punkt | Blockiert |
|---|---|---|
| 1 | Impressumsdaten: Anschrift, USt-IdNr./Steuernummer, Berufsbezeichnung, Verantwortlicher nach § 5 DDG | **Go-Live** |
| 2 | Inhaltliche Freigabe der Datenschutzerklärung (Hetzner als Auftragsverarbeiter, Server-Logs, Calendly-Verlinkung) | **Go-Live** |
| 3 | GitHub-Account der Beraterin für den CMS-Login | CMS-Nutzung |
| 4 | Logo als Vektordatei + persönliches Businessfoto | Design-Finalisierung |
| 5 | Strato-Zugang zur DNS-Verwaltung (A-Record-Änderung) | DNS-Umstellung |
| 6 | Freigabe der Referenzdarstellung, insbesondere der 5-Mio-Euro-Angabe beim DAX-Projekt | Referenzseite |
| 7 | PDF „Aktuelles Beratungsprofil“ (optionaler Download) | Über mich |
| 8 | Verantwortung für Server-Patches und Backups langfristig klären | Betrieb |

## 9. Bewusst nicht im MVP

Datenbanken, Benutzerkonten, Tracking, Newsletter, Self-hosted Buchungssystem,
BPM Quickstart, digitale Produkte, Online-Kurse, BPM Self-Assessment.
Architektur bleibt für diese Erweiterungen offen (siehe Design.md, Abschnitt 8).
