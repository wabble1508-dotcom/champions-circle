"""Erzeugt die statischen Seiten von Champions Circle Club e.V.: python3 build.py
Gemeinsamer Kopf/Fuß hier, Seiteninhalte unten in PAGES. Gelb markierte Stellen (class="todo") sind Platzhalter."""
from pathlib import Path

NAME = "Champions Circle Club e.V."
MAIL = "info@champions-circle-club.de"  # Platzhalter – echte Adresse eintragen
TODO = lambda s: f'<span class="todo">{s}</span>'

NAV = [("index.html", "Start"), ("ueber-uns.html", "Über uns"), ("angebote.html", "Angebote"),
       ("galerie.html", "Galerie"), ("mitmachen.html", "Mitmachen"), ("kontakt.html", "Kontakt")]

ICONS = {
    "ball": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="9"/><path d="m12 7 4 3-1.5 5h-5L8 10z"/></svg>',
    "bolt": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M13 3 4 14h7l-1 7 9-11h-7z"/></svg>',
    "heart": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 20s-7-4.4-7-10a4 4 0 0 1 7-2.6A4 4 0 0 1 19 10c0 5.6-7 10-7 10z"/></svg>',
    "users": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="9" cy="8" r="3.5"/><path d="M2.5 20a6.5 6.5 0 0 1 13 0M16 4.5a3.5 3.5 0 0 1 0 7M21.5 20a6.5 6.5 0 0 0-4-6"/></svg>',
    "star": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="m12 3 2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1-4.4-4.3 6.1-.9z"/></svg>',
    "book": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M4 5a2 2 0 0 1 2-2h14v16H6a2 2 0 0 0-2 2zM4 21V5"/></svg>',
}

def card(icon, title, text):
    return f'<div class="card reveal"><div class="ico">{ICONS[icon]}</div><h3>{title}</h3><p>{text}</p></div>'

def page(file, title, desc, body, crumb=None):
    nav = "".join(f'<li><a href="{h}"{" aria-current=\"page\"" if h == file else ""}>{t}</a></li>' for h, t in NAV)
    head = ""
    if crumb:
        eyebrow, h1, lead = crumb
        head = f'''<div class="page-head"><div class="wrap">
  <nav class="crumbs" aria-label="Pfad"><a href="index.html">Start</a> / {h1}</nav>
  <p class="eyebrow">{eyebrow}</p><h1>{h1}</h1><p class="lead">{lead}</p>
</div></div>'''
    return f'''<!doctype html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} · {NAME}</title>
<meta name="description" content="{desc}">
<meta property="og:title" content="{title} · {NAME}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="assets/img/logo.jpg">
<link rel="icon" type="image/png" href="assets/img/favicon.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Montserrat:wght@600;700;800&family=Source+Sans+3:wght@400;600;700&display=swap">
<link rel="stylesheet" href="assets/style.css">
</head>
<body>
<div class="topbar"><div class="wrap"><a href="angebote.html#zeiten">Trainingszeiten</a><a href="mitmachen.html">Mitglied werden</a><a href="mailto:{MAIL}">{MAIL}</a></div></div>
<header class="site"><div class="wrap">
  <a class="logo" href="index.html" aria-label="Startseite"><img src="assets/img/logo-mark.png" alt="Logo Champions Circle Club" width="48" height="47"><span class="logo-text"><b>Champions Circle Club</b>e.V. · Dortmund</span></a>
  <nav class="main" id="nav" aria-label="Hauptmenü"><ul>{nav}</ul></nav>
  <button class="menu-toggle" id="menuToggle" type="button" aria-expanded="false" aria-controls="nav">Menü</button>
  <a class="btn btn-gold" href="mitmachen.html#spenden">Unterstützen</a>
</div></header>
<div class="pattern" aria-hidden="true"></div>
<main>
{head}
{body}
</main>
<div class="pattern" aria-hidden="true"></div>
<footer>
  <div class="wrap grid">
    <div class="stack" style="gap:.6rem"><img class="foot-logo" src="assets/img/logo-mark.png" alt="" width="90" height="88"><p>{NAME}<br>Dortmund</p><p>„Gemeinsam werden wir Champions.“</p></div>
    <div><h3>Verein</h3><ul><li><a href="ueber-uns.html">Über uns</a></li><li><a href="ueber-uns.html#team">Trainerteam</a></li><li><a href="galerie.html">Galerie</a></li></ul></div>
    <div><h3>Angebote</h3><ul><li><a href="angebote.html#fussball">Fußballtraining</a></li><li><a href="angebote.html#athletik">Athletik &amp; Koordination</a></li><li><a href="angebote.html#zeiten">Trainingszeiten</a></li></ul></div>
    <div><h3>Mitmachen</h3><ul><li><a href="mitmachen.html">Mitglied werden</a></li><li><a href="mitmachen.html#spenden">Spenden</a></li><li><a href="kontakt.html">Kontakt</a></li></ul></div>
  </div>
  <div class="legal"><div class="wrap"><span>© 2026 {NAME}</span><span><a href="impressum.html">Impressum</a> · <a href="datenschutz.html">Datenschutz</a></span></div></div>
</footer>
<script src="assets/main.js"></script>
</body>
</html>
'''

CTA = '''<div class="wrap section"><div class="cta reveal"><div><h2>Komm ins Training!</h2><p>Ein Probetraining ist jederzeit kostenlos. Melde dich einfach bei uns – wir freuen uns auf dich.</p></div><a class="btn btn-gold" href="kontakt.html">Probetraining anfragen</a></div></div>'''

PAGES = {}

PAGES["index.html"] = ("Start", "Champions Circle Club e.V. Dortmund: Fußball- und Athletiktraining für Kinder und Jugendliche – mit Herz, Teamgeist und Respekt.", f'''
<section class="hero"><img class="bg" src="assets/img/team.jpg" alt="">
  <div class="wrap">
    <p class="eyebrow">Sportverein · Dortmund</p>
    <h1>Gemeinsam werden wir <span>Champions.</span></h1>
    <p class="lead">Fußball- und Athletiktraining für Kinder und Jugendliche. Wir fördern Talent, Teamgeist und Selbstvertrauen – auf dem Platz und im Leben.</p>
    <div class="btns"><a class="btn btn-gold" href="kontakt.html">Probetraining anfragen</a><a class="btn btn-ghost" href="angebote.html">Unsere Angebote</a></div>
  </div>
</section>
<div class="wrap"><div class="facts">
  <div class="fact reveal"><b>6–16</b><span>Jahre – Kinder &amp; Jugendliche</span></div>
  <div class="fact reveal"><b>100&nbsp;%</b><span>Ehrenamt &amp; Leidenschaft</span></div>
  <div class="fact reveal"><b>1 Team</b><span>Egal woher du kommst</span></div>
  <div class="fact reveal"><b>Gratis</b><span>Probetraining</span></div>
</div></div>
<div class="wrap section grid-2">
  <div class="stack reveal"><p class="eyebrow">Wer wir sind</p><h2>Mehr als nur Training</h2>
    <p class="lead">Der Champions Circle Club e.V. ist ein gemeinnütziger Verein aus Dortmund. Unsere Trainer begleiten Kinder und Jugendliche mit gezieltem Fußball-, Athletik- und Koordinationstraining.</p>
    <p>Im Mittelpunkt stehen Gemeinschaft, Respekt und Durchhaltevermögen. Jedes Kind soll bei uns erleben, was es erreichen kann – unabhängig von Herkunft oder Geldbeutel.</p>
    <div><a class="btn btn-ghost" href="ueber-uns.html">Mehr über uns</a></div></div>
  <div class="photo reveal"><img src="assets/img/trainer.jpg" alt="Trainer und Spieler mit Daumen hoch auf dem Kunstrasenplatz" loading="lazy"></div>
</div>
<div class="wrap section" style="padding-top:0">
  <p class="eyebrow">Was wir tun</p><h2>Unsere Schwerpunkte</h2>
  <div class="cards">
    {card("ball", "Fußballtraining", "Technik, Ballgefühl und Spielverständnis – altersgerecht und mit viel Spaß.")}
    {card("bolt", "Athletik &amp; Koordination", "Sprünge, Hürden, Leiter und Parcours für Schnelligkeit, Kraft und Beweglichkeit.")}
    {card("users", "Teamgeist", "Wir gewinnen und verlieren zusammen – und lernen dabei, füreinander einzustehen.")}
    {card("heart", "Werte &amp; Persönlichkeit", "Respekt, Fairness und Selbstvertrauen gehören bei uns zu jedem Training.")}
  </div>
</div>
{CTA}''')

PAGES["ueber-uns.html"] = ("Über uns", "Wer wir sind: Ziele, Werte und Trainerteam des Champions Circle Club e.V. in Dortmund.", f'''
<div class="wrap section grid-2">
  <div class="stack reveal"><h2>Unsere Geschichte</h2>
    <p>Der Champions Circle Club e.V. wurde in Dortmund von Menschen gegründet, die eines verbindet: die Leidenschaft für Sport und für junge Menschen. Gegründet wurde der Verein am 4. Oktober 2025 als gemeinnützige Organisation der freien Jugendhilfe.</p>
    <p>Was mit einer kleinen Trainingsgruppe begann, ist heute ein Verein, in dem Kinder und Jugendliche aus ganz Dortmund gemeinsam trainieren, wachsen und Freundschaften schließen.</p>
    <h3>Unser Leitbild</h3>
    <ul class="checks"><li>Jedes Kind ist willkommen – unabhängig von Herkunft, Religion oder Einkommen.</li><li>Wir fördern sportliche Talente gezielt und mit Geduld.</li><li>Respekt, Fairness und Zusammenhalt sind unser Fundament.</li><li>Wir arbeiten eng mit Eltern, Schulen und Vereinen zusammen.</li></ul></div>
  <div class="photo reveal"><img src="assets/img/team.jpg" alt="Gruppenfoto der Kinder und Trainer mit Kalendern auf dem Sportplatz" loading="lazy"></div>
</div>
<div class="wrap section" style="padding-top:0">
  <p class="eyebrow">Unser Logo</p><h2>Der Kreis der Champions</h2>
  <div class="cards">
    {card("star", "Der Stern", "Steht für Ziele, Träume und den Ehrgeiz, über sich hinauszuwachsen.")}
    {card("users", "Die Figuren", "Fünf Menschen im Kreis – niemand gewinnt allein, wir halten zusammen.")}
    {card("heart", "Der Kreis", "Unsere Gemeinschaft: offen, schützend und für alle da.")}
  </div>
</div>
<div class="wrap section" id="team" style="padding-top:0">
  <p class="eyebrow">Trainerteam &amp; Vorstand</p><h2>Die Menschen hinter dem Verein</h2>
  <p class="lead" style="margin-top:.6rem">Unser Team arbeitet ehrenamtlich – mit Erfahrung, Geduld und viel Herz.</p>
  <h3 style="margin-top:1.8rem">Vorstand</h3>
  <div class="cards" style="margin-top:1rem">
    <div class="card person reveal"><img src="assets/img/team-4.jpg" alt="Elvis Bate Tanyi" loading="lazy"><h3>Elvis Bate Tanyi</h3><p>Vorstandsvorsitzender</p></div>
    <div class="card person reveal"><div class="nophoto"><img src="assets/img/logo-mark.png" alt=""></div><h3>Ibrahima Diallo</h3><p>Stellvertretender Vorsitzender</p></div>
    <div class="card person reveal"><div class="nophoto"><img src="assets/img/logo-mark.png" alt=""></div><h3>Thomas Harrison</h3><p>Schatzmeister</p></div>
    <div class="card person reveal"><div class="nophoto"><img src="assets/img/logo-mark.png" alt=""></div><h3>Nicole Asare</h3><p>Schriftführerin</p></div>
  </div>
  <h3 style="margin-top:2.2rem">Trainerteam</h3>
  <div class="cards" style="margin-top:1rem">
    <div class="card person reveal"><img src="assets/img/team-3.jpg" alt="Trainer" loading="lazy"><h3>Trainer</h3><p>Athletik &amp; Fußball</p></div>
    <div class="card person reveal"><img src="assets/img/team-2.jpg" alt="Trainer" loading="lazy"><h3>Trainer</h3><p>Koordination &amp; Fußball</p></div>
  </div>
</div>
{CTA}''', ("Über uns", "Über uns", "Ein Verein aus Dortmund für Kinder und Jugendliche – mit Sport, Werten und Gemeinschaft."))

PAGES["angebote.html"] = ("Angebote", "Fußball-, Athletik- und Koordinationstraining für Kinder und Jugendliche in Dortmund. Trainingszeiten und Probetraining.", f'''
<div class="wrap section grid-2" id="fussball">
  <div class="stack reveal"><p class="eyebrow">Fußball</p><h2>Fußballtraining</h2>
    <p>Im Fußballtraining verbessern Kinder und Jugendliche ihre Technik, ihr Passspiel und ihr Spielverständnis. Wir trainieren in kleinen Gruppen, damit jedes Kind genug Ballkontakte bekommt.</p>
    <ul class="checks"><li>Ballführung, Dribbling, Passen und Torschuss</li><li>Spielformen und Kleinfeldspiele</li><li>Individuelle Förderung für Vereinsspieler</li></ul></div>
  <div class="photo reveal"><img src="assets/img/huerden-trainer.jpg" alt="Trainer begleitet Jungen beim Hürdenlauf" loading="lazy"></div>
</div>
<div class="wrap section grid-2" id="athletik" style="padding-top:0">
  <div class="photo reveal"><img src="assets/img/training-sprung.jpg" alt="Jugendlicher springt über Hürden beim Athletiktraining" loading="lazy"></div>
  <div class="stack reveal"><p class="eyebrow">Athletik</p><h2>Athletik &amp; Koordination</h2>
    <p>Mit Hürden, Hütchen, Koordinationsleiter und Parcours trainieren wir Schnelligkeit, Sprungkraft, Gleichgewicht und Beweglichkeit – die Grundlage für jede Sportart.</p>
    <ul class="checks"><li>Sprint- und Reaktionstraining</li><li>Sprungkraft und Stabilität</li><li>Verletzungsvorbeugung</li></ul></div>
</div>
<div class="wrap section" style="padding-top:0">
  <h2>Was uns ausmacht</h2>
  <div class="cards">
    {card("users", "Kleine Gruppen", "Mehr Aufmerksamkeit für jedes Kind und schnellere Fortschritte.")}
    {card("star", "Feriencamps &amp; Aktionen", "Besondere Trainingstage, Camps und Ausflüge im Jahr.")}
    {card("book", "Werte-Training", "Gespräche über Respekt, Fairness, Schule und Ziele gehören dazu.")}
  </div>
</div>
<div class="wrap section" id="zeiten" style="padding-top:0">
  <p class="eyebrow">Trainingszeiten</p><h2>Wann &amp; wo wir trainieren</h2>
  <p class="lead" style="margin-top:.6rem">{TODO("Beispielzeiten – bitte echte Zeiten und Sportplatz eintragen.")}</p>
  <div class="schedule">
    <div class="slot reveal"><b>Dienstag</b><span>17:00–18:30 · Fußball &amp; Technik (6–11 Jahre)</span></div>
    <div class="slot reveal"><b>Donnerstag</b><span>17:00–18:30 · Athletik &amp; Koordination (10–16 Jahre)</span></div>
    <div class="slot reveal"><b>Samstag</b><span>10:00–12:00 · Gemeinsames Training aller Gruppen</span></div>
  </div>
  <p class="note" style="margin-top:1rem">Ort: {TODO("Sportplatz, Straße, PLZ Dortmund")}</p>
</div>
{CTA}''', ("Angebote", "Unsere Angebote", "Training für Kinder und Jugendliche, die mehr aus sich herausholen wollen."))

PAGES["galerie.html"] = ("Galerie", "Bilder aus Training und Vereinsleben des Champions Circle Club e.V.", '''
<div class="wrap section"><div class="gallery">
  <figure class="reveal"><img src="assets/img/team.jpg" alt="Gruppenfoto mit Kalendern" loading="lazy"><figcaption>Unsere Gruppe mit dem neuen Vereinskalender</figcaption></figure>
  <figure class="reveal"><img src="assets/img/training-sprung.jpg" alt="Sprung über Hürden" loading="lazy"><figcaption>Sprungkraft-Training über Hürden</figcaption></figure>
  <figure class="reveal"><img src="assets/img/trainer.jpg" alt="Trainer und Spieler" loading="lazy"><figcaption>Daumen hoch nach dem Training</figcaption></figure>
  <figure class="reveal"><img src="assets/img/training-parcours.jpg" alt="Koordinationsparcours mit Trainer" loading="lazy"><figcaption>Koordinationsparcours</figcaption></figure>
  <figure class="reveal"><img src="assets/img/huerden-trainer.jpg" alt="Trainer begleitet Jungen beim Hürdenlauf" loading="lazy"><figcaption>Hürden und Hütchen – Schritt für Schritt</figcaption></figure>
  <figure class="reveal"><img src="assets/img/slalom-eltern.jpg" alt="Kinder beim Slalom, Eltern schauen zu" loading="lazy"><figcaption>Slalom-Training – Eltern feuern an</figcaption></figure>
  <figure class="reveal"><img src="assets/img/start-sprint.jpg" alt="Junge beim Antritt am Hütchen" loading="lazy"><figcaption>Antritt und Reaktion</figcaption></figure>
  <figure class="reveal"><img src="assets/img/stangen-1.jpg" alt="Junge läuft durch Koordinationsstangen" loading="lazy"><figcaption>Koordination über die Stangen</figcaption></figure>
  <figure class="reveal"><img src="assets/img/stangen-2.jpg" alt="Junge springt über Stangen, Gruppe wartet" loading="lazy"><figcaption>Sprungkraft im Sommertraining</figcaption></figure>
</div></div>''', ("Einblicke", "Galerie", "Momente aus Training, Spielen und Vereinsleben."))

PAGES["mitmachen.html"] = ("Mitmachen", "Mitglied werden, spenden oder ehrenamtlich helfen beim Champions Circle Club e.V. in Dortmund.", f'''
<div class="wrap section">
  <div class="cards" style="margin-top:0">
    <div class="card reveal"><div class="ico">{ICONS["ball"]}</div><h3>Mitglied werden</h3><p>Kinder und Jugendliche trainieren bei uns als Mitglied. Starte mit einem kostenlosen Probetraining. Der Beitrag richtet sich nach dem Beschluss der Mitgliederversammlung.</p><a href="assets/docs/Mitgliedsantrag-Champions-Circle-Club.pdf" download>Mitgliedsantrag (PDF) →</a><a href="assets/docs/Mitgliedsantrag-Champions-Circle-Club.docx" download>Mitgliedsantrag (Word) →</a></div>
    <div class="card reveal"><div class="ico">{ICONS["users"]}</div><h3>Ehrenamt</h3><p>Du möchtest als Trainer:in, Betreuer:in oder im Hintergrund helfen? Wir freuen uns über jede Unterstützung.</p><a href="kontakt.html">Kontakt aufnehmen →</a></div>
    <div class="card reveal"><div class="ico">{ICONS["star"]}</div><h3>Partner &amp; Sponsoren</h3><p>Unternehmen, Schulen und Vereine: Unterstützen Sie Trikots, Material oder Camps und zeigen Sie Engagement in Dortmund.</p><a href="kontakt.html">Partner werden →</a></div>
  </div>
</div>
<div class="wrap section grid-2" id="spenden" style="padding-top:0">
  <div class="stack reveal"><p class="eyebrow">Spenden</p><h2>Jeder Euro kommt bei den Kindern an</h2>
    <p>Mit Ihrer Spende finanzieren wir Trainingsmaterial, Bälle, Trikots, Platzmieten und Ausflüge – und ermöglichen Kindern aus Familien mit wenig Geld die Teilnahme.</p>
    <ul class="checks"><li>25 € – ein neuer Trainingsball</li><li>50 € – Hütchen- und Hürdenset</li><li>100 € – Trikotsatz-Zuschuss</li></ul></div>
  <div class="info reveal stack" style="gap:.4rem"><h3>Spendenkonto</h3>
    <p>Kontoinhaber: Champions Circle Club e.V.</p><p>Bank: Sparkasse Dortmund</p><p>IBAN: DE61 4405 0199 0971 0194 68</p><p>BIC: DORTDE33XXX</p><p>Verwendungszweck: Spende</p>
    <p class="note">{TODO("Gemeinnützigkeit / Spendenquittung bestätigen.")}</p></div>
</div>''', ("Mitmachen", "Mitmachen &amp; unterstützen", "Ob als Mitglied, Ehrenamtliche:r, Partner oder Spender:in – werde Teil unseres Kreises."))

PAGES["kontakt.html"] = ("Kontakt", "Kontakt zum Champions Circle Club e.V. in Dortmund – Probetraining, Mitgliedschaft und Partnerschaften.", f'''
<div class="wrap section grid-2" style="align-items:start">
  <div class="stack reveal"><h2>Schreib uns</h2>
    <p>Fragen zum Training, Probetraining oder zur Mitgliedschaft? Wir melden uns schnell zurück.</p>
    <div class="info stack" style="gap:.3rem"><b>{NAME}</b><span>z.&nbsp;Hd. Elvis Bate Tanyi<br>Brunnenstraße 21<br>44145 Dortmund</span><span>E-Mail: <a href="mailto:{MAIL}">{MAIL}</a></span><span>Telefon: {TODO("…")}</span><span>Instagram: {TODO("@…")}</span></div></div>
  <form class="contact reveal" data-mail="{MAIL}">
    <label>Name<input name="name" required autocomplete="name"></label>
    <label>E-Mail<input name="email" type="email" required autocomplete="email"></label>
    <label>Anliegen<select name="topic"><option>Probetraining</option><option>Mitgliedschaft</option><option>Ehrenamt</option><option>Partnerschaft / Sponsoring</option><option>Sonstiges</option></select></label>
    <label>Nachricht<textarea name="message" rows="5" required></textarea></label>
    <button class="btn btn-gold" type="submit">Nachricht senden</button>
    <p class="note">Das Formular öffnet Ihr E-Mail-Programm. Hinweise in der <a href="datenschutz.html">Datenschutzerklärung</a>.</p>
  </form>
</div>''', ("Kontakt", "Kontakt", "Wir freuen uns auf deine Nachricht."))

PAGES["impressum.html"] = ("Impressum", "Impressum des Champions Circle Club e.V.", f'''
<div class="wrap section"><div class="prose">
  <h2>Angaben gemäß § 5 DDG</h2>
  <p>{NAME}<br>Brunnenstraße 21<br>44145 Dortmund</p>
  <p>Vertreten durch den Vorstand: Elvis Bate Tanyi (Vorstandsvorsitzender), Ibrahima Diallo (stellv. Vorsitzender)</p>
  <p>Registergericht: {TODO("Amtsgericht …")}<br>Registernummer: {TODO("VR …")}</p>
  <h2>Kontakt</h2><p>E-Mail: {MAIL}<br>Telefon: {TODO("…")}</p>
  <h2>Verantwortlich für den Inhalt nach § 18 Abs. 2 MStV</h2><p>Elvis Bate Tanyi, Brunnenstraße 21, 44145 Dortmund</p>
  <h2>Haftung für Inhalte und Links</h2><p>Wir erstellen die Inhalte dieser Seiten mit Sorgfalt, übernehmen aber keine Gewähr für Richtigkeit und Vollständigkeit. Für Inhalte verlinkter externer Seiten sind ausschließlich deren Betreiber verantwortlich.</p>
  <h2>Bildrechte</h2><p>Alle Fotos: {NAME}. Veröffentlichung mit Einverständnis der abgebildeten Personen bzw. ihrer Erziehungsberechtigten.</p>
</div></div>''', ("Rechtliches", "Impressum", ""))

PAGES["datenschutz.html"] = ("Datenschutz", "Datenschutzerklärung des Champions Circle Club e.V.", f'''
<div class="wrap section"><div class="prose">
  <p class="note">{TODO("Vorlage – vor Veröffentlichung prüfen lassen (z. B. mit einem Datenschutz-Generator).")}</p>
  <h2>1. Verantwortlicher</h2><p>{NAME}, Brunnenstraße 21, 44145 Dortmund, E-Mail: {MAIL}</p>
  <h2>2. Hosting und Server-Logs</h2><p>Beim Aufruf dieser Website verarbeitet der Hosting-Anbieter technisch notwendige Daten (IP-Adresse, Zeitpunkt, aufgerufene Seite, Browser). Rechtsgrundlage ist Art. 6 Abs. 1 lit. f DSGVO.</p>
  <h2>3. Schriftarten</h2><p>Diese Seite lädt Schriftarten von Google Fonts. Dabei wird Ihre IP-Adresse an Google übertragen. {TODO("Empfehlung: Schriften lokal einbinden.")}</p>
  <h2>4. Kontakt per E-Mail</h2><p>Wenn Sie uns schreiben, verarbeiten wir Ihre Angaben ausschließlich zur Bearbeitung Ihrer Anfrage (Art. 6 Abs. 1 lit. b bzw. f DSGVO) und löschen sie, sobald sie nicht mehr benötigt werden.</p>
  <h2>5. Fotos</h2><p>Fotos von Kindern und Jugendlichen veröffentlichen wir nur mit Einwilligung der Erziehungsberechtigten. Eine Einwilligung kann jederzeit widerrufen werden.</p>
  <h2>6. Ihre Rechte</h2><p>Sie haben das Recht auf Auskunft, Berichtigung, Löschung, Einschränkung, Datenübertragbarkeit und Widerspruch sowie auf Beschwerde bei einer Aufsichtsbehörde (LDI NRW).</p>
</div></div>''', ("Rechtliches", "Datenschutz", ""))

out = Path(__file__).parent
for file, spec in PAGES.items():
    title, desc, body, *crumb = spec
    (out / file).write_text(page(file, title, desc, body, crumb[0] if crumb else None), encoding="utf-8")
print("Seiten erzeugt:", ", ".join(PAGES))
