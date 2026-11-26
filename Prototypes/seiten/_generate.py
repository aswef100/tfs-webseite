# -*- coding: utf-8 -*-
"""Erzeugt die Prototyp-Seiten. Inhalte: Design.md (Content V1.0).
Struktur entspricht der späteren Astro-Aufteilung:
head()/foot() = BaseLayout, BODIES = src/pages/*.astro"""

FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com">\n'
 '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
 '<link href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@400;500;600;700'
 '&family=Inter:wght@400;500;600&family=Playfair+Display:ital,wght@0,500;0,700;1,500'
 '&display=swap" rel="stylesheet">')

NAVITEMS = [("leistungen.html","Leistungen"),("referenzen.html","Referenzen"),
            ("insights.html","Insights"),("ueber-mich.html","Über mich")]
MAIL = "asja.wefelnberg@tf-strategy.de"
LINKEDIN = "https://www.linkedin.com/in/asjawefelnberg/"

def head(title, desc, current):
    nav = "".join('<a href="%s"%s>%s</a>' % (h,' aria-current="page"' if h==current else '',t)
                  for h,t in NAVITEMS)
    return f"""<!DOCTYPE html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} – True Flow Strategy</title>
<meta name="description" content="{desc}">
<!-- Entwicklungsprototyp: nicht öffentlich (Design.md, Hinweise zur Umsetzung) -->
<meta name="robots" content="noindex, nofollow">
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

def cta(headline, text, label="Kontakt aufnehmen"):
    return f"""
<section class="cta-band">
  <div class="shell cta-band__inner">
    <div style="margin-right:auto;max-width:34ch">
      <h2 style="margin-bottom:var(--s-2)">{headline}</h2>
      <p class="lede" style="margin:0">{text}</p>
    </div>
    <a class="btn btn--primary" href="kontakt.html">{label} <span class="btn__arrow">&rarr;</span></a>
  </div>
</section>"""

def foot(flag):
    return f"""</main>
<footer class="site-footer">
  <div class="shell">
    <div class="site-footer__inner" style="align-items:flex-start;padding-bottom:var(--s-4)">
      <div style="max-width:30ch">
        <span class="wordmark__text" style="font-size:1.05rem">True <em>flow</em> <small>strategy</small></span>
        <p style="margin:.6rem 0 0;font-size:var(--step--1)">Strategisches Business Process
        Management &amp; Transformation</p>
        <p style="margin:.3rem 0 0;font-family:var(--font-display);font-style:italic;
        font-size:var(--step-1);color:var(--lilac)">Turning complexity into clarity.</p>
      </div>
      <nav style="flex-direction:column;gap:.5rem">
        <a href="leistungen.html">Leistungen</a><a href="referenzen.html">Referenzen</a>
        <a href="insights.html">Insights</a><a href="ueber-mich.html">Über mich</a>
        <a href="kontakt.html">Kontakt</a>
      </nav>
      <nav style="flex-direction:column;gap:.5rem">
        <!-- Rechtliche Seiten technisch vorbereitet, Inhalte folgen (Design.md, 07) -->
        <a href="#">Impressum</a><a href="#">Datenschutz</a>
        <a href="{LINKEDIN}">LinkedIn</a>
      </nav>
    </div>
    <div class="site-footer__inner" style="border-top:1px solid var(--rule-dark);padding-top:var(--s-3)">
      <span>&copy; 2026 True Flow Strategy &middot; Asja Wefelnberg</span>
      <span>Köln, Deutschland</span>
    </div>
  </div>
</footer>
<div class="proto-flag">Entwicklungsprototyp · {flag} · nicht öffentlich</div>
<script>
var b=document.querySelector('.burger'),n=document.getElementById('nav');
b.addEventListener('click',function(){{
  var open=n.classList.toggle('is-open');
  b.setAttribute('aria-expanded',open);
}});
</script>
</body>
</html>"""

def page(fn, title, desc, current, body, flag, ctablock):
    open(fn,'w').write(head(title,desc,current) + body + ctablock + foot(flag))
    print("  ", fn)

CTA_STD = cta("Lassen Sie uns ins Gespräch kommen.",
  "Ich freue mich auf einen Austausch über Ihre Ausgangssituation und eine mögliche Zusammenarbeit.")

# ===================================================================
# 01 – STARTSEITE
# ===================================================================
body = """
<section class="hero">
  <div class="shell grid">
    <div class="hero__text">
      <p class="eyebrow">Strategic Business Process Management &amp; Transformation</p>
      <h1>Turning complexity into <em class="mark">clarity.</em></h1>
      <p class="hero__sub">Prozessmanagement weitergedacht.</p>
      <p class="hero__body">Ich unterstütze Organisationen im Wachstum und in Transformation dabei,
      ihr Prozessmanagement strategisch auszurichten, klare Prozessstrukturen aufzubauen und diese
      gezielt für ihre Unternehmensentwicklung zu nutzen.</p>
      <p class="claim"><span>Klare Prozessarchitekturen</span><span>Wirksame Governance</span><span>Skalierbare Organisationen</span></p>
      <div class="hero__ctas">
        <a class="btn btn--primary" href="leistungen.html">Leistungen entdecken <span class="btn__arrow">&rarr;</span></a>
        <a class="btn btn--ghost" href="kontakt.html">Kontakt aufnehmen</a>
      </div>
    </div>
    <div class="hero__visual">
      <svg class="flowline" viewBox="0 0 420 300" role="img" aria-label="Abstrakte Grafik: uneinheitliche Linien ordnen sich zu parallelen Bahnen">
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
      <p class="eyebrow">Typische Ausgangssituationen</p>
      <h2>Vom Prozessdschungel zur <em>steuerbaren Prozesslandschaft.</em></h2>
      <p class="lede">Viele Unternehmen haben bereits in ihr Prozessmanagement investiert. Dennoch
      besteht häufig eine Lücke zwischen dokumentierten Prozessen und einer tatsächlich
      prozessorientierten Organisation.</p>
    </div>
    <ul class="ch__list">
      <li><span class="idx">01</span><span class="txt">Historisch gewachsene und uneinheitliche Prozesslandschaften</span></li>
      <li><span class="idx">02</span><span class="txt">Fehlende End-to-End-Transparenz</span></li>
      <li><span class="idx">03</span><span class="txt">Unklare Rollen und Verantwortlichkeiten</span></li>
      <li><span class="idx">04</span><span class="txt">Prozessmanagement ohne erkennbaren Beitrag zur Unternehmenssteuerung</span></li>
      <li><span class="idx">05</span><span class="txt">Fehlende Prozessgrundlagen für Transformation, KI und Automatisierung</span></li>
    </ul>
    <div class="ch__head" style="grid-column:1/span 12">
      <p class="note-inline">Auch Organisationen, die ihr Prozessmanagement erstmals systematisch
      aufbauen möchten, unterstütze ich bei der Entwicklung einer passenden Struktur.</p>
    </div>
  </div>
</section>

<section class="band">
  <div class="shell grid">
    <div class="ex__head">
      <p class="eyebrow">Meine Beratungsschwerpunkte</p>
      <h2>Vier Felder, in denen Prozessarbeit <em>strategisch wirksam</em> wird.</h2>
    </div>
    <a class="field" href="leistungen.html"><span class="field__no">01</span><span>
      <h3>BPM-Aufbau &amp; Prozessarchitektur</h3>
      <p>Aufbau und Weiterentwicklung von Prozesslandschaften, End-to-End-Strukturen und
      skalierbaren BPM-Frameworks.</p>
    </span></a>
    <a class="field" href="leistungen.html"><span class="field__no">02</span><span>
      <h3>Governance &amp; Process Ownership</h3>
      <p>Gestaltung von Rollen, Verantwortlichkeiten und Entscheidungsstrukturen sowie deren
      Verankerung in der Organisation.</p>
    </span></a>
    <a class="field" href="leistungen.html"><span class="field__no">03</span><span>
      <h3>Prozessgetriebene Transformation</h3>
      <p>Begleitung von Transformationsprogrammen aus Prozessperspektive und Verbindung fachlicher,
      technologischer und organisatorischer Anforderungen.</p>
    </span></a>
    <a class="field" href="leistungen.html"><span class="field__no">04</span><span>
      <h3>Prozessanalyse &amp; Optimierung</h3>
      <p>Identifikation von Verbesserungspotenzialen sowie Entwicklung von Maßnahmen zur
      Harmonisierung, Standardisierung und Automatisierung.</p>
    </span></a>
    <div style="grid-column:1/span 12;margin-top:var(--s-4)">
      <a class="btn btn--ghost" href="leistungen.html">Mehr zu meinen Leistungen <span class="btn__arrow">&rarr;</span></a>
    </div>
  </div>
</section>

<section class="band band--graphite">
  <div class="shell grid">
    <div class="approach__text">
      <p class="eyebrow">Mein Beratungsansatz</p>
      <h2 style="font-size:var(--step-4);margin-bottom:var(--s-3)">Beyond <em>processes.</em></h2>
      <p class="lede" style="margin-bottom:var(--s-3)">Prozessmanagement ist für mich keine isolierte
      Disziplin. Es verbindet Unternehmensstrategie, operative Abläufe, Technologie und Organisation.</p>
      <p class="lede" style="margin-bottom:var(--s-4)">Mein Anspruch ist es, gemeinsam mit meinen
      Kunden Strukturen zu entwickeln, die verständlich, angemessen und im Arbeitsalltag nutzbar sind.</p>
      <a class="btn btn--onDark" href="ueber-mich.html">Mehr über meine Arbeitsweise <span class="btn__arrow">&rarr;</span></a>
    </div>
    <div class="approach__visual">
      <svg class="dimensions" viewBox="0 0 460 360" role="img"
           aria-label="Fünf verbundene Dimensionen: Strategie, Prozesse, Technologie, Organisation, Menschen">
        <circle class="ring" cx="230" cy="180" r="120"/>
        <line x1="230" y1="60" x2="344" y2="143"/>
        <line x1="344" y1="143" x2="301" y2="277"/>
        <line x1="301" y1="277" x2="160" y2="277"/>
        <line x1="160" y1="277" x2="116" y2="143"/>
        <line x1="116" y1="143" x2="230" y2="60"/>
        <circle class="node" cx="230" cy="60" r="7"/>
        <circle class="node" cx="344" cy="143" r="7"/>
        <circle class="node" cx="301" cy="277" r="7"/>
        <circle class="node" cx="160" cy="277" r="7"/>
        <circle class="node" cx="116" cy="143" r="7"/>
        <text x="230" y="38" text-anchor="middle">Strategie</text>
        <text x="360" y="130" text-anchor="start">Prozesse</text>
        <text x="317" y="305" text-anchor="middle">Technologie</text>
        <text x="144" y="305" text-anchor="middle">Organisation</text>
        <text x="100" y="130" text-anchor="end">Menschen</text>
      </svg>
    </div>
  </div>
</section>

<section class="impact">
  <div class="shell impact__inner">
    <span class="impact__label">Erfahrung und Referenzen</span>
    <dl><dt>15+</dt><dd>beratene Organisationen</dd></dl>
    <dl><dt>200+</dt><dd>strukturierte und weiterentwickelte Prozesse</dd></dl>
    <dl><dt>6+</dt><dd>Jahre Beratungserfahrung</dd></dl>
  </div>
</section>

<section class="band">
  <div class="shell grid">
    <div class="cs__head">
      <h2>Ausgewählte <em>Projekte.</em></h2>
      <p class="lede" style="margin-top:var(--s-2)">Erfahrung aus internationalen
      Transformationsprogrammen, dem Aufbau von BPM-Strukturen und der Weiterentwicklung
      komplexer Prozesslandschaften.</p>
    </div>
    <div class="cs__all"><a class="btn btn--ghost" href="referenzen.html">Alle</a></div>
    <a class="cs-card" href="referenzen.html">
      <span class="cs-card__meta">Manufacturing</span>
      <h3>Aufbau und Weiterentwicklung eines unternehmensweiten BPM</h3>
      <span class="cs-card__more">Projekt ansehen <span class="btn__arrow">&rarr;</span></span>
    </a>
    <a class="cs-card" href="referenzen.html">
      <span class="cs-card__meta">Medizintechnik</span>
      <h3>Intercompany-Prozessoptimierung im Rahmen eines BPM-Piloten</h3>
      <span class="cs-card__more">Projekt ansehen <span class="btn__arrow">&rarr;</span></span>
    </a>
    <a class="cs-card" href="referenzen.html">
      <span class="cs-card__meta">Telekommunikation</span>
      <h3>End-to-End-Prozessdesign in einer komplexen IT-Landschaft</h3>
      <span class="cs-card__more">Projekt ansehen <span class="btn__arrow">&rarr;</span></span>
    </a>
    <div style="grid-column:1/span 12;margin-top:var(--s-4)">
      <a class="btn btn--ghost" href="referenzen.html">Ausgewählte Projekte ansehen <span class="btn__arrow">&rarr;</span></a>
    </div>
  </div>
</section>

<section class="band band--graphite">
  <div class="shell grid">
    <div class="ins__head">
      <p class="eyebrow">Insights</p>
      <h2>Perspektiven, Methoden und <em>Impulse.</em></h2>
      <p class="lede" style="margin-top:var(--s-2)">Rund um modernes Prozessmanagement.</p>
    </div>
    <!-- Zeigt ausschließlich veröffentlichte Beiträge. Solange keiner veröffentlicht ist,
         entfällt diese Sektion auf der Live-Seite automatisch (Design.md, 01 + 05). -->
    <div class="empty-state">
      <strong>Noch keine veröffentlichten Beiträge</strong>
      Diese Sektion erscheint, sobald der erste Insight veröffentlicht ist.
      Im Prototyp bleibt sie zur Ansicht sichtbar.
    </div>
    <div style="grid-column:1/span 12;margin-top:var(--s-4)">
      <a class="btn btn--onDark" href="insights.html">Alle Insights entdecken <span class="btn__arrow">&rarr;</span></a>
    </div>
  </div>
</section>

<section class="about">
  <div class="shell grid">
    <div class="about__photo">
      <!-- PLATZHALTER: persönliches Businessfoto (Design.md, 01) -->
      <div class="photo-ph"><span>Businessfoto</span></div>
    </div>
    <div class="about__text">
      <p class="eyebrow">Über mich</p>
      <h2>Asja Wefelnberg</h2>
      <p class="hero__sub" style="margin-bottom:var(--s-3)">Unabhängige Unternehmensberaterin und
      strategische Sparringspartnerin für Business Process Management.</p>
      <p>Ich verbinde analytisches und strukturiertes Arbeiten mit einem ganzheitlichen Blick auf
      Organisationen und die Menschen, die sie gestalten.</p>
      <a class="btn btn--ghost" href="ueber-mich.html">Mehr über mich <span class="btn__arrow">&rarr;</span></a>
    </div>
  </div>
</section>"""
print("Erzeuge Seiten:")
page("index.html","Strategisches Business Process Management",
 "Unabhängige Beratung für strategisches Business Process Management, Prozessarchitektur, Governance und Transformation.",
 "index.html", body, "Startseite",
 cta("Lassen Sie uns ins Gespräch kommen.",
     "Sie möchten Ihr Prozessmanagement aufbauen, weiterentwickeln oder stärker in Ihrer Organisation verankern?"))

# ===================================================================
# 02 – LEISTUNGEN
# ===================================================================
SERVICES = [
 ("1","BPM-Aufbau &amp; Prozessarchitektur",
  "Eine konsistente Prozessarchitektur schafft Orientierung und bildet die Grundlage für ein "
  "unternehmensweites Prozessmanagement.",
  ["BPM-Strategie und Zielbild",
   "Aufbau und Weiterentwicklung von Prozesslandschaften und Process Houses",
   "Definition von End-to-End-Prozessen",
   "Analyse bestehender Prozessstrukturen und Identifikation von Redundanzen",
   "Ableitung und Einordnung von Business Capabilities",
   "Entwicklung von BPM-Roadmaps"]),
 ("2","Governance &amp; Process Ownership",
  "Damit Prozessmanagement über die Dokumentation hinausgeht, braucht es klare "
  "Verantwortlichkeiten und einen Anschluss an bestehende Entscheidungs- und Steuerungsstrukturen.",
  ["Entwicklung von BPM-Governance-Frameworks","Rollenmodelle und Verantwortlichkeiten",
   "Gestaltung von Process Ownership","Integration in bestehende Operating Models",
   "Prozess-KPIs und Review-Zyklen","Befähigung der verantwortlichen Rollen"]),
 ("3","Prozessgetriebene Transformation",
  "Eine belastbare Prozessbasis hilft Unternehmen, technologische und organisatorische "
  "Veränderungen fachlich fundiert zu gestalten.",
  ["Prozessberatung im Rahmen von ERP- und S/4HANA-Transformationen",
   "End-to-End-Zielprozessdesign","Prozessharmonisierung und Standardisierung",
   "Fit-to-Standard-Workshops","Abstimmung fachlicher und technischer Anforderungen",
   "Vorbereitung von Automatisierungs- und KI-Initiativen aus Prozessperspektive"]),
 ("4","Prozessanalyse &amp; Optimierung",
  "Nicht jeder Prozess benötigt denselben Grad an Aufmerksamkeit. Im Mittelpunkt steht die Frage, "
  "wo Veränderungen einen relevanten Beitrag zu den Unternehmenszielen leisten können.",
  ["Analyse von Schwachstellen und Verbesserungspotenzialen","Entwicklung von Zielprozessen",
   "Bewertung und Priorisierung von Maßnahmen",
   "Unterstützung bei der Entwicklung von Business Cases","KPI-gestützte Prozessverbesserung",
   "Fachliche Begleitung der Umsetzung"]),
]
MODULES = [
 ("BPM Reality Check",
  "Standortbestimmung des bestehenden Prozessmanagements, Identifikation zentraler Handlungsfelder "
  "und Ableitung einer priorisierten Entwicklungsroadmap."),
 ("BPM Quickstart",
  "Strukturierter Aufbau eines unternehmensweiten Prozessmanagements – vom Zielbild über die "
  "initiale Prozesslandschaft bis zu einer passenden Basis-Governance."),
 ("BPM Scale-up",
  "Weiterentwicklung historisch gewachsener BPM-Strukturen mit dem Ziel, Komplexität zu reduzieren "
  "und eine konsistente, skalierbare Prozessarchitektur zu schaffen."),
 ("Strengthening Process Ownership",
  "Analyse und Weiterentwicklung von Prozessverantwortung mit Fokus auf Rollen, Mandate, "
  "Entscheidungsrechte und die Integration in bestehende Steuerungsstrukturen."),
]
COLLAB = [
 ("Strategisches Sparring",
  "Unabhängige fachliche Beratung für BPM-Verantwortliche, Transformation Leads und Führungskräfte."),
 ("Abgegrenzte Beratungsmandate",
  "Gemeinsame Bearbeitung einer konkreten strategischen oder konzeptionellen Aufgabenstellung."),
 ("Längerfristige Projektbegleitung",
  "Kontinuierliche fachliche und methodische Begleitung beim Aufbau und der Weiterentwicklung von "
  "BPM-Strukturen sowie in Transformationsprogrammen."),
 ("Workshops &amp; Enablement",
  "Konzeption und Moderation gezielter Arbeitsformate zur gemeinsamen Lösungsentwicklung, "
  "Entscheidungsfindung und Befähigung interner Verantwortlicher."),
]
body = """
<section class="page-hero">
  <div class="shell grid">
    <div class="page-hero__text">
      <p class="breadcrumb"><a href="index.html">Startseite</a> <span>/</span> <span>Leistungen</span></p>
      <h1>Strategisches <em>Prozessmanagement.</em></h1>
      <p class="lede">Jede Organisation hat andere Anforderungen an ihr Prozessmanagement.
      Entscheidend ist, eine Struktur zu entwickeln, die zu den Unternehmenszielen, dem
      organisatorischen Kontext und dem jeweiligen Reifegrad passt.</p>
    </div>
    <div class="page-hero__aside">
      <p style="margin:0;color:var(--graphite)">Ich unterstütze Unternehmen sowohl beim erstmaligen
      Aufbau als auch bei der gezielten Weiterentwicklung bestehender BPM-Strukturen.</p>
    </div>
  </div>
</section>

<section class="band">
  <div class="shell grid">
    <div class="ex__head">
      <p class="eyebrow">Beratungsschwerpunkte</p>
    </div>
"""
for no, title, text, items in SERVICES:
    lis = "".join("<li>%s</li>" % i for i in items)
    body += f"""    <article class="service">
      <span class="service__no">{no}</span>
      <div><h2>{title}</h2><p>{text}</p></div>
      <div><h3 style="font-family:var(--font-ui);font-size:.72rem;font-weight:600;
      letter-spacing:.14em;text-transform:uppercase;color:var(--ink-muted);margin-bottom:var(--s-2)">
      Leistungsbausteine</h3><ul class="service__list">{lis}</ul></div>
    </article>
"""
body += """  </div>
</section>

<section class="band band--quiet">
  <div class="shell grid">
    <div class="ex__head">
      <p class="eyebrow">Ausgewählte Beratungsangebote</p>
      <h2 style="font-size:var(--step-4)">Klar umrissene <em>Formate.</em></h2>
      <p class="lede" style="margin-top:var(--s-2)">Die folgenden Angebote adressieren typische
      Ausgangssituationen und können individuell auf die Organisation zugeschnitten werden.</p>
    </div>
"""
for title, text in MODULES:
    body += f"""    <article class="module"><h3>{title}</h3><p>{text}</p></article>
"""
body += """  </div>
</section>

<section class="band">
  <div class="shell grid">
    <div class="ex__head">
      <p class="eyebrow">Möglichkeiten der Zusammenarbeit</p>
      <h2 style="font-size:var(--step-4)">Formen der <em>Zusammenarbeit.</em></h2>
    </div>
"""
for i,(title,text) in enumerate(COLLAB,1):
    body += f"""    <div class="collab"><span class="collab__no">0{i}</span>
      <div><h3>{title}</h3><p>{text}</p></div></div>
"""
body += """  </div>
</section>

<section class="band band--quiet">
  <div class="shell grid">
    <div class="approach__text" style="grid-column:1/span 7">
      <p class="eyebrow">Methoden und Technologien</p>
      <h2 style="font-size:var(--step-3);margin-bottom:var(--s-3)">Methodenoffen und
      <em>technologieoffen.</em></h2>
      <p style="color:var(--graphite);max-width:52ch">Meine Beratung ist grundsätzlich methoden- und
      technologieoffen. Je nach Aufgabenstellung arbeite ich unter anderem mit:</p>
      <p class="tech"><span>BPMN 2.0</span><span>SAP Signavio</span><span>Prozess-KPIs</span><span>Process Mining</span></p>
      <p style="color:var(--graphite);max-width:52ch;margin:0">Methoden und Technologien dienen
      dabei einem konkreten fachlichen Zweck.</p>
    </div>
  </div>
</section>"""
page("leistungen.html","Leistungen",
 "Beratungsschwerpunkte, Beratungsangebote und Formen der Zusammenarbeit im strategischen Prozessmanagement.",
 "leistungen.html", body, "Leistungen",
 cta("Lassen Sie uns ins Gespräch kommen.",
     "Ich freue mich auf einen Austausch über Ihre Ausgangssituation und eine mögliche Zusammenarbeit.",
     "Über eine Zusammenarbeit sprechen"))

# ===================================================================
# 03 – REFERENZEN (fünf Projekte, ohne Detailseiten)
# ===================================================================
REFS = [
 ("Aufbau und Weiterentwicklung eines unternehmensweiten Prozessmanagements",
  "Manufacturing","International tätiger Industriehersteller",
  "Beratung bei der Weiterentwicklung des unternehmensweiten Business Process Managements im "
  "Kontext einer S/4HANA-Transformation.",
  ["Entwicklung von End-to-End-Prozesslandkarten",
   "Weiterentwicklung der Prozessarchitektur und BPM-Governance",
   "Beratung der BPM-Verantwortlichen",
   "Methodische Begleitung der Fachbereiche bei der Prozessharmonisierung und -optimierung",
   "Befähigung von Process Ownern und Key Usern"], None),
 ("Intercompany-Prozessoptimierung im Rahmen eines BPM-Piloten",
  "Medizintechnik","International tätiger Hersteller von Brillengläsern und Medizintechniklösungen",
  "Analyse und Weiterentwicklung eines Intercompany-Prozesses im Purchase-to-Pay-Umfeld als Teil "
  "einer BPM-Pilotinitiative.",
  ["Analyse bestehender Prozesse und Schwachstellen",
   "Entwicklung eines End-to-End-Zielprozesses",
   "Identifikation von Verbesserungspotenzialen und Entwicklung eines Business Case",
   "Beratung zu Rollen und Verantwortlichkeiten",
   "Ableitung fachlicher Anforderungen für die IT"], None),
 ("End-to-End-Prozessdesign in einer komplexen IT-Landschaft",
  "Telekommunikation","Deutscher DAX-Konzern",
  "Mitarbeit in einem organisationsübergreifenden Projekt zur Harmonisierung und Digitalisierung "
  "des Order-to-Delivery-Prozesses.",
  ["Analyse der bestehenden Prozess- und Systemlandschaft",
   "Entwicklung eines abgestimmten Zielprozesses",
   "Übersetzung fachlicher Anforderungen in User Stories",
   "Abstimmung mit internationalen Implementierungsteams"],
  "Im Rahmen des Projekts wurde ein jährliches Einsparpotenzial von rund fünf Millionen Euro identifiziert."),
 ("Entwicklung einer Prozesslandschaft als Grundlage für Unternehmenswachstum",
  "Technologie","Internationales Technologieunternehmen",
  "Unterstützung beim Aufbau einer neuen Prozesslandschaft im Kontext der langfristigen "
  "Wachstumsstrategie des Unternehmens.",
  ["Analyse relevanter Kernprozesse","Konzeption und Moderation von Prozessworkshops",
   "Methodische Begleitung des Projektteams","Coaching in der Prozessmodellierung"], None),
 ("Länderübergreifender Aufbau eines Business Process Managements",
  "Erneuerbare Energien","Internationaler Service Provider",
  "Aufbau einer Prozesslandschaft unter Einbindung internationaler Tochtergesellschaften.",
  ["Leitung des BPM-Teilprojekts für Spanien und Italien",
   "Konzeption und Moderation von Prozessworkshops",
   "Identifikation und Begleitung von Optimierungsmaßnahmen",
   "Aufbau der Prozesslandschaft in SAP Signavio",
   "Befähigung von Business Process Managern und Key Usern"], None),
]
body = """
<section class="page-hero">
  <div class="shell grid">
    <div class="page-hero__text">
      <p class="breadcrumb"><a href="index.html">Startseite</a> <span>/</span> <span>Referenzen</span></p>
      <h1>Ausgewählte <em>Beratungsprojekte.</em></h1>
      <p class="lede">Meine Projekterfahrung umfasst den Aufbau und die Weiterentwicklung von
      Business Process Management, Prozessoptimierung und die Begleitung von
      Transformationsprogrammen in unterschiedlichen Branchen.</p>
    </div>
    <div class="page-hero__aside">
      <p style="margin:0;color:var(--graphite)">Die folgenden Projekte geben einen Einblick in meine
      bisherigen Aufgabenstellungen und fachlichen Beiträge.</p>
    </div>
  </div>
</section>

<section class="band">
  <div class="shell grid">
    <!-- PRÜFEN: Formulierung mit der Beraterin abstimmen. Design.md verlangt, Projekte aus
         früheren Anstellungen nicht als Mandate von True Flow Strategy darzustellen. -->
    <div class="notice">
      <p>Alle Projekte sind anonymisiert dargestellt. Ein Teil der Projekte entstand im Rahmen
      früherer Anstellungen als Beraterin und nicht als direktes Mandat von True Flow Strategy.</p>
    </div>
"""
for title, branche, kunde, desc, items, extra in REFS:
    lis = "".join("<li>%s</li>" % i for i in items)
    note = f'<p class="ref__note">{extra}</p>' if extra else ""
    body += f"""    <article class="ref">
      <div class="ref__head">
        <h2>{title}</h2>
        <dl class="ref__meta">
          <div><dt>Branche</dt><dd>{branche}</dd></div>
          <div><dt>Kunde</dt><dd>{kunde}</dd></div>
        </dl>
        <p>{desc}</p>{note}
      </div>
      <div class="ref__body">
        <h3>Mein Beitrag</h3>
        <ul>{lis}</ul>
      </div>
    </article>
"""
body += """  </div>
</section>"""
page("referenzen.html","Referenzen",
 "Ausgewählte Beratungsprojekte aus Manufacturing, Medizintechnik, Telekommunikation, Technologie und erneuerbaren Energien.",
 "referenzen.html", body, "Referenzen", CTA_STD)

# ===================================================================
# 04 – ÜBER MICH
# ===================================================================
VALUES = [
 ("Unabhängigkeit","Eigenständig denken und Empfehlungen aus fachlicher Überzeugung geben."),
 ("Klarheit","Komplexe Zusammenhänge verständlich machen und sich auf das Wesentliche konzentrieren."),
 ("Sinnhaftigkeit","Methoden und Technologien dort einsetzen, wo sie einen konkreten Nutzen stiften."),
 ("Aufrichtigkeit","Offen kommunizieren und auch schwierige Themen konstruktiv ansprechen."),
 ("Ganzheitlichkeit","Organisation, Prozesse und Menschen in ihrer Wechselwirkung betrachten."),
]
CAREER = [
 ("Seit Februar 2026","Selbstständige Unternehmensberaterin",""),
 ("2023–2026","Detecon International",
  "Managerin, Business Technology, Business Process Management &amp; Application Digitization"),
 ("2020–2023","c.con Management Consulting","Beraterin / Senior Beraterin"),
 ("Akademisch","M.A. Kulturwirt",
  "Betriebswirtschaftslehre, Wirtschaftsgeographie und Kulturwissenschaften"),
]
QUALS = ["SAP Certified Application Associate – SAP Signavio","Certified Pega Business Architect",
 "Professional Scrum Master I","Professional Scrum Product Owner I",
 "ARIS Process Modeler Associate","Data-Driven Process Improvement"]

body = """
<section class="page-hero">
  <div class="shell grid">
    <div class="page-hero__text">
      <p class="breadcrumb"><a href="index.html">Startseite</a> <span>/</span> <span>Über mich</span></p>
      <h1>Hallo, ich bin <em>Asja Wefelnberg.</em></h1>
      <p class="lede">Unabhängige Unternehmensberaterin für strategisches Prozessmanagement
      und Transformation.</p>
    </div>
  </div>
</section>

<section class="band">
  <div class="shell grid">
    <div class="about__photo">
      <!-- PLATZHALTER: persönliches Businessfoto -->
      <div class="photo-ph"><span>Businessfoto</span></div>
    </div>
    <div class="about__text prose">
      <h2 style="font-size:var(--step-3);margin-top:0">Was mich antreibt</h2>
      <p>Nach mehreren Jahren in der Unternehmensberatung habe ich mich bewusst für die
      Selbstständigkeit entschieden.</p>
      <p>Ich möchte näher an meinen Kunden und ihren tatsächlichen Herausforderungen arbeiten,
      mich auf Themen konzentrieren, die ich für sinnvoll und relevant halte, und meine Beratung
      nach meinen eigenen Überzeugungen gestalten.</p>
      <p>Für mich bedeutet Unabhängigkeit auch, bestehende Ansätze hinterfragen zu können, eine
      eigene Perspektive einzubringen und eine klare Haltung zu zeigen.</p>
      <p>Am Prozessmanagement interessiert mich insbesondere das Zusammenspiel von Strategie,
      Prozessen, Technologie, Organisation und Menschen. Mich beschäftigt die Frage, wie Unternehmen
      ihre Strukturen so gestalten können, dass sie im Alltag funktionieren und gleichzeitig Raum
      für Weiterentwicklung lassen.</p>
    </div>
  </div>
</section>

<section class="band band--quiet">
  <div class="shell grid">
    <div class="article-body prose" style="grid-column:1/span 7">
      <h2 style="margin-top:0">Wie ich arbeite</h2>
      <p>Ich arbeite analytisch, strukturiert und mit einem Blick für das große Ganze. Dabei ist es
      mir wichtig, die individuellen Gegebenheiten einer Organisation zu verstehen, bevor ich
      Lösungen entwickle.</p>
      <p>Ich bringe gerne eigene Perspektiven ein, hinterfrage bestehende Ansätze und spreche auch
      unbequeme Themen offen an. Gleichzeitig lege ich großen Wert auf eine vertrauensvolle und
      wertschätzende Zusammenarbeit.</p>
      <p>Meine Rolle verstehe ich als unabhängige Sparringspartnerin, die gemeinsam mit ihren Kunden
      an sinnvollen und tragfähigen Lösungen arbeitet.</p>
    </div>
  </div>
</section>

<section class="band">
  <div class="shell grid">
    <div class="ex__head">
      <p class="eyebrow">Was mir in der Beratung wichtig ist</p>
      <h2 style="font-size:var(--step-4)">Fünf <em>Haltungen.</em></h2>
    </div>
"""
for title, text in VALUES:
    body += f"""    <div class="principle"><h3>{title}</h3><p>{text}</p></div>
"""
body += """  </div>
</section>

<section class="band band--quiet">
  <div class="shell grid">
    <div class="ex__head">
      <p class="eyebrow">Beruflicher Hintergrund</p>
      <h2 style="font-size:var(--step-4)">Stationen.</h2>
    </div>
    <ul class="timeline">
"""
for when, what, detail in CAREER:
    d = f"<p>{detail}</p>" if detail else ""
    body += f"""      <li><span class="when">{when}</span><div><h3>{what}</h3>{d}</div></li>
"""
body += """    </ul>
  </div>
</section>

<section class="band">
  <div class="shell grid">
    <div class="ex__head">
      <p class="eyebrow">Ausgewählte Qualifikationen</p>
    </div>
    <ul class="quals">
"""
for q in QUALS:
    body += f"      <li>{q}</li>\n"
body += """    </ul>
    <!-- OPTIONAL: Download Beratungsprofil – Datei liegt noch nicht vor -->
    <div class="download" style="grid-column:1/span 12">
      <div>
        <strong>Aktuelles Beratungsprofil</strong>
        <span>PDF · Datei wird noch bereitgestellt</span>
      </div>
      <a class="btn btn--ghost" href="#">Profil herunterladen <span class="btn__arrow">&darr;</span></a>
    </div>
  </div>
</section>"""
page("ueber-mich.html","Über mich",
 "Asja Wefelnberg – unabhängige Unternehmensberaterin für strategisches Prozessmanagement und Transformation.",
 "ueber-mich.html", body, "Über mich", CTA_STD)

# ===================================================================
# 05 – INSIGHTS (Entwürfe werden nicht öffentlich angezeigt)
# ===================================================================
body = """
<section class="page-hero">
  <div class="shell grid">
    <div class="page-hero__text">
      <p class="breadcrumb"><a href="index.html">Startseite</a> <span>/</span> <span>Insights</span></p>
      <h1>Wissen und <em>Perspektiven.</em></h1>
      <p class="lede">Fachartikel, Methoden und Impulse rund um strategisches Prozessmanagement,
      Organisationsentwicklung und Transformation.</p>
    </div>
    <div class="page-hero__aside">
      <p style="margin:0;color:var(--graphite)">Raum für eigene fachliche Perspektiven, Erfahrungen
      aus der Beratungspraxis und praxisorientierte Arbeitshilfen.</p>
    </div>
  </div>
</section>

<section class="band">
  <div class="shell grid">
    <div class="ex__head">
      <p class="eyebrow">Content-Kategorien</p>
    </div>
    <div class="category"><h3>Fachartikel</h3>
      <p>Perspektiven und Impulse aus der Beratungspraxis.</p></div>
    <div class="category"><h3>Executive Papers &amp; Whitepaper</h3>
      <p>Vertiefende Ausarbeitungen für Entscheiderinnen und Entscheider.</p></div>
    <div class="category"><h3>Methoden &amp; Tools</h3>
      <p>Praxisorientierte Arbeitshilfen und Leitfäden.</p></div>
  </div>
</section>

<section class="band band--quiet">
  <div class="shell grid">
    <!-- Veröffentlichte Beiträge erscheinen hier. Noch ist keiner freigegeben.
         ENTWÜRFE (Design.md, 05) – bewusst NICHT öffentlich gerendert:
         - DRAFT  Strengthening Process Ownership (Executive Paper)
                  Wie muss eine Organisation gestaltet sein, damit Prozessverantwortung
                  tatsächlich wirksam werden kann?
         - DRAFT  BPM Quickstart (Methoden & Tools) – Status: In Entwicklung
         - IDEE   1.000 dokumentierte Prozesse – und trotzdem keine Transparenz
         - IDEE   Process Owner ohne Mandat
         - IDEE   Die Renaissance des Prozessmanagements durch KI und Automatisierung
         - IDEE   Wie viel Prozessmanagement braucht eine Organisation wirklich?
         Filterfunktionen folgen erst bei einer größeren Anzahl veröffentlichter Inhalte. -->
    <div class="empty-state">
      <strong>Die ersten Beiträge erscheinen in Kürze.</strong>
      Inhalte werden erst nach Fertigstellung und Freigabe veröffentlicht.
    </div>
  </div>
</section>"""
page("insights.html","Insights",
 "Fachartikel, Executive Papers und Methoden rund um strategisches Prozessmanagement.",
 "insights.html", body, "Insights", CTA_STD)

# ===================================================================
# 06 – KONTAKT
# ===================================================================
body = f"""
<section class="page-hero">
  <div class="shell grid">
    <div class="page-hero__text">
      <p class="breadcrumb"><a href="index.html">Startseite</a> <span>/</span> <span>Kontakt</span></p>
      <h1>Lassen Sie uns ins <em>Gespräch kommen.</em></h1>
      <p class="lede">Sie beschäftigen sich mit dem Aufbau oder der Weiterentwicklung Ihres
      Prozessmanagements und suchen eine unabhängige fachliche Perspektive?</p>
    </div>
  </div>
</section>

<section class="band">
  <div class="shell grid">
    <div class="contact__main">
      <p style="color:var(--graphite);max-width:48ch;margin-top:0">Ich freue mich auf einen
      Austausch über Ihre Ausgangssituation und eine mögliche Zusammenarbeit.</p>
      <!-- Kein Kontaktformular, kein Terminbuchungssystem (Design.md, 06) -->
      <dl>
        <div class="contact-line"><dt>Name</dt><dd>Asja Wefelnberg</dd></div>
        <div class="contact-line"><dt>Rolle</dt><dd>Independent Management Consultant</dd></div>
        <div class="contact-line"><dt>E-Mail</dt>
          <dd><a href="mailto:{MAIL}">{MAIL}</a></dd></div>
        <div class="contact-line"><dt>LinkedIn</dt>
          <dd><a href="{LINKEDIN}">asjawefelnberg</a></dd></div>
        <div class="contact-line"><dt>Standort</dt><dd>Köln, Deutschland</dd></div>
      </dl>
      <div style="margin-top:var(--s-4)">
        <a class="btn btn--primary" href="mailto:{MAIL}">E-Mail schreiben <span class="btn__arrow">&rarr;</span></a>
      </div>
    </div>
    <div class="contact__aside">
      <svg class="flowline" viewBox="0 0 420 260" role="img"
           aria-label="Abstrakte Grafik: Linien laufen auf einen Punkt zu">
        <circle cx="300" cy="130" r="82"/>
        <path d="M8 40 C 120 40, 150 130, 300 130"/>
        <path class="accent" d="M8 110 C 140 110, 170 130, 300 130"/>
        <path d="M8 180 C 120 180, 160 130, 300 130"/>
        <path d="M8 240 C 150 240, 180 130, 300 130"/>
      </svg>
    </div>
  </div>
</section>"""
page("kontakt.html","Kontakt",
 "Kontakt zu Asja Wefelnberg, True Flow Strategy – per E-Mail oder LinkedIn.",
 "kontakt.html", body, "Kontakt", "")

# ===================================================================
# VORLAGE – Case-Study-Detailseite (in V1 NICHT verlinkt)
# Design.md, 03: „Separate Detailseiten sind zunächst nicht erforderlich.“
# Bleibt als Vorlage für spätere Versionen erhalten.
# ===================================================================
body = """
<section class="band band--quiet" style="padding-block:var(--s-3)">
  <div class="shell">
    <p class="notice" style="margin:0;grid-column:auto"><strong>Vorlage, nicht Teil von V1.</strong>
    Laut Content V1.0 sind separate Detailseiten für Referenzen zunächst nicht erforderlich.
    Diese Seite ist nirgends verlinkt und dient als Vorlage für spätere Versionen.</p>
  </div>
</section>

<section class="page-hero">
  <div class="shell grid">
    <div class="page-hero__text">
      <p class="eyebrow">Manufacturing</p>
      <h1>Aufbau und Weiterentwicklung eines <em>unternehmensweiten BPM.</em></h1>
      <p class="lede">Beratung bei der Weiterentwicklung des unternehmensweiten Business Process
      Managements im Kontext einer S/4HANA-Transformation.</p>
    </div>
  </div>
</section>

<section class="band">
  <div class="shell grid">
    <dl class="facts">
      <div><dt>Branche</dt><dd>Manufacturing</dd></div>
      <div><dt>Kunde</dt><dd>Industriehersteller</dd></div>
      <div><dt>Rolle</dt><dd>Beratung</dd></div>
      <div><dt>Kontext</dt><dd>S/4HANA-Transformation</dd></div>
    </dl>
    <div class="article-body prose">
      <h2>Ausgangssituation</h2>
      <p>Platzhalter – wird je Projekt befüllt.</p>
      <h2>Herausforderung</h2>
      <p>Platzhalter – wird je Projekt befüllt.</p>
      <h2>Mein Beitrag</h2>
      <div class="step"><span class="step__no">01</span><div><h3>Schritt</h3>
        <p>Platzhalter.</p></div></div>
      <div class="step"><span class="step__no">02</span><div><h3>Schritt</h3>
        <p>Platzhalter.</p></div></div>
      <div class="result"><h2>Ergebnis</h2>
        <ul><li>Platzhalter – nur freigegebene Ergebnisse veröffentlichen.</li></ul></div>
    </div>
  </div>
</section>"""
page("_vorlage-referenz-detail.html","Vorlage Case Study",
 "Vorlage für Referenz-Detailseiten, in Version 1 nicht verlinkt.",
 "referenzen.html", body, "Vorlage · nicht verlinkt", CTA_STD)
