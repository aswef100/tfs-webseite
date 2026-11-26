# AGENTS.md – True Flow Strategy

Website für **True Flow Strategy**, die unabhängige BPM-Beratung von Asja Wefelnberg.
Domain: `tf-strategy.de`. Rollen: Maik Sanders baut die Website, Asja Wefelnberg ist Inhaberin
und pflegt später die Inhalte selbst.

Sprache in Code-Kommentaren, Commits und Antworten: **Deutsch**.

---

## Projektzustand

| Phase | Stand |
|---|---|
| Anforderungen & Setup-Entscheidungen | abgeschlossen |
| Design-Prototyp (statisches HTML/CSS) | abgeschlossen, Content V1.0 eingearbeitet |
| Astro-Projekt | **noch nicht begonnen** |

Der aktuelle Stand ist ein statischer Prototyp unter [`Prototypes/seiten/`](Prototypes/seiten/).
Es gibt noch kein `package.json`, kein Repo, keinen Server.

---

## Verbindliche Dokumente

Vor inhaltlichen oder gestalterischen Änderungen **immer zuerst lesen**:

| Datei | Inhalt |
|---|---|
| [Requirements/Design.md](Requirements/Design.md) | Content V1.0 – alle Seitentexte, Tonalität, Vorgaben. **Die Inhaltsquelle.** |
| [Requirements/Setup.md](Requirements/Setup.md) | Technische Entscheidungen, Abweichungen vom Briefing (5a), geänderte Festlegungen (5b) |
| [Requirements/Roadmap.md](Requirements/Roadmap.md) | Umsetzungsplan in 11 Phasen, offene Zulieferungen |
| [Requirements/Project.md](Requirements/Project.md) | Ursprüngliche Rahmenbeschreibung |

Bei Widersprüchen gilt: **Design.md (Content V1.0) schlägt ältere Festlegungen.**
Setup.md Abschnitt 5b listet, was dadurch bereits überschrieben wurde.

---

## Verzeichnisse

```
Assets/              Logo.jpeg (nur Raster, kein Vektor – siehe Offene Punkte)
Prototypes/
  index.html         Übersichtsseite über alle Prototyp-Varianten
  variante-a..d*.html  Designvarianten, Archiv. A/B/C verworfen, D gewählt
  seiten/            AKTUELLER PROTOTYP – klickbare Website
    _generate.py     erzeugt alle Seiten; Inhalte stehen hier drin
    style.css        Designsystem, Vorlage für src/styles/
    *.html           generiert – NICHT direkt editieren
Requirements/        Briefings und Planung
```

### Prototyp-Seiten ändern

Die HTML-Dateien in `Prototypes/seiten/` sind **generiert**. Änderungen gehören in
`_generate.py`, danach:

```bash
cd Prototypes/seiten && python3 _generate.py
```

`_generate.py` bildet bereits die spätere Astro-Struktur ab: `head()`/`foot()` entsprechen dem
`BaseLayout`, die `body`-Blöcke den `src/pages/*.astro`.

---

## Geplanter Stack

Astro (statisch) · Playfair Display + Inter + Space Grotesk, lokal gehostet · Sveltia CMS unter
`/admin` mit GitHub-OAuth · privates GitHub-Repo · Hetzner Cloud VPS mit Docker Compose und Caddy ·
Staging auf `staging.tf-strategy.de` mit Basic Auth · Domain und Postfach bleiben bei Strato.

Bewusst **nicht** im MVP: Datenbanken, Benutzerkonten, Tracking, Newsletter, Kontaktformular,
Terminbuchung.

---

## Harte Regeln

Diese Punkte sind keine Stilfragen – sie bitte nicht ohne Rücksprache ändern:

1. **Nichts erfinden.** Keine Kundennamen, Testimonials, Projektergebnisse, Kennzahlen,
   Lebenslaufstationen oder rechtlichen Angaben. Fehlende Inhalte werden als Platzhalter
   angelegt und im Quelltext mit `PLATZHALTER` oder `PRÜFEN` markiert.
2. **Gelb ist keine Textfarbe auf Hell.** `#FFD300` auf Weiß erreicht rund 1,4:1. Gelb nur für
   Flächen, Linien und Buttons mit dunkler Schrift. Carbon Black auf Gelb liegt bei etwa 11:1.
3. **Soft Lilac `#F6EEFD` ist Textfarbe auf dunklen Flächen**, keine Sektionsfläche. Es ist die
   Schriftfarbe des Logos. Helle Bänder nutzen das abgeleitete Neutral `#F3F3F1`.
4. **Keine Endlos-Scrollseite.** Startseite verdichtet halten, Vertiefungen auf die Unterseiten.
5. **Keine zusätzlichen Animationen oder Dekoelemente**, keine neuen Marketingclaims.
6. **Entwürfe nicht öffentlich rendern.** Nicht freigegebene Insights bleiben Kommentare im
   Quelltext.
7. **Die Seite ist ein nicht öffentlicher Entwicklungsprototyp.** Alle Seiten tragen
   `noindex, nofollow`, bis anders entschieden wird.
8. **Keine externen Requests im Frontend.** Ausnahme: Google Fonts im Prototyp, in Produktion
   lokal gehostet.
9. **Keine erfundenen rechtlichen Angaben.** Impressum und Datenschutz bleiben Gerüste, bis die
   echten Daten vorliegen.

---

## Corporate Design

| Farbe | Hex | Verwendung |
|---|---|---|
| Carbon Black | `#202020` | dunkle Flächen, Headlines |
| Graphite | `#333533` | Header, Footer, sekundäre Dunkelflächen, Fließtext |
| Signature Yellow | `#FFD300` | Akzent, Buttons, Marker |
| Bright Yellow | `#FFEE32` | Logo-Ring, Hover, Akzente auf Dunkel |
| Soft Grey | `#D6D6D6` | Linien, Rahmen |
| Soft Lilac | `#F6EEFD` | Text auf dunklen Flächen |
| White | `#FFFFFF` | Hintergrund |

Abgeleitet: `#F3F3F1` ruhige helle Fläche, `#6B6D6B` gedämpfter Text, `#4A4C4A` Linien auf Dunkel.

Typografie: **Playfair Display** für Headlines mit kursiven Akzenten (greift das `flow` im Logo
auf), **Inter** für Fließtext, **Space Grotesk** für Zahlen, Labels und Mikrotypografie.

---

## Offene Punkte

Diese Dinge fehlen und blockieren Teile der Arbeit – nicht raten, sondern nachfragen:

- Impressumsdaten (Anschrift, USt-IdNr., § 5 DDG) – **blockiert den Go-Live**
- Freigabe der Datenschutzerklärung
- Logo als Vektordatei, ersatzweise der Name der Originalschrift.
  Die Wortmarke ist derzeit mit Playfair Display nachgebaut
- Persönliches Businessfoto
- Freigabe der Referenzdarstellung, besonders der 5-Mio-Euro-Angabe beim DAX-Projekt
- GitHub-Account der Beraterin für den CMS-Login

Vollständige Liste in [Requirements/Setup.md](Requirements/Setup.md), Abschnitt 8.
