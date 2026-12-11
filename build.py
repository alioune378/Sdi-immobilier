import os, html
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "public")
A = '<svg class="arrow" viewBox="0 0 14 14" aria-hidden="true"><path d="M1 7h11M8 3l4 4-4 4" fill="none" stroke="currentColor" stroke-width="1.4"/></svg>'
CIRC = '<svg width="30" height="30" viewBox="0 0 28 28" aria-hidden="true"><circle cx="14" cy="14" r="12.5" fill="none" stroke="#C99A2E"/><path d="M8 14h11M15 10l4 4-4 4" fill="none" stroke="#C99A2E" stroke-width="1.3"/></svg>'

NAV = [("index.html", "Accueil"), ("histoire.html", "Notre histoire"), ("expertise.html", "Expertise"),
       ("realisations.html", "Réalisations"), ("projets.html", "Projets"), ("investir.html", "Investir"),
       ("magazine.html", "Actualités")]
EXTRA = [("diaspora.html", "Espace Diaspora"), ("proprietaires.html", "Propriétaires fonciers"),
         ("methode.html", "Notre méthode"), ("contact.html", "Contact")]

def header(cur, inner):
    links = "".join(f'<a href="{h}"{" aria-current=\"page\"" if h == cur else ""}>{t.upper()}</a>' for h, t in NAV)
    drawer = "".join(f'<a href="{h}">{t}</a>' for h, t in NAV + EXTRA)
    logo = "logo-h-dark.png" if inner else "logo-full-color.png"
    return f'''<header class="top{' inner' if inner else ''}"><div class="bar">
<a class="brand" href="index.html"><img src="assets/{logo}" alt="Sène Développement Immobilier — accueil"></a>
<div class="menu"><nav aria-label="Navigation principale">{links}</nav>
<div class="lang"><b>FR</b><span title="Version anglaise en préparation">EN</span></div>
<a class="pill" href="contact.html">Nous contacter {A}</a>
<button class="burger" aria-expanded="false" aria-controls="drawer" aria-label="Ouvrir le menu"><svg width="20" height="14" viewBox="0 0 20 14" aria-hidden="true"><path d="M0 1h20M0 7h20M8 13h12" stroke="currentColor" stroke-width="1.6"/></svg></button></div></div>
<div class="drawer" id="drawer">{drawer}</div></header>'''

FOOT = f'''<footer class="foot"><div class="wrap"><div class="g">
<div><img src="assets/logo-full-dark.png" alt="Sène Développement Immobilier"><p style="margin-top:16px">Promotion immobilière · Expertise foncière · Aménagement · Morcellement · Construction</p><p style="margin-top:6px">Dakar, Sénégal</p><p class="sig">Construire aujourd'hui. Transmettre demain.</p></div>
<div><h3>Entreprise</h3><ul><li><a href="histoire.html">Notre histoire</a></li><li><a href="expertise.html">Nos domaines d'expertise</a></li><li><a href="realisations.html">Nos réalisations</a></li><li><a href="projets.html">Nos projets</a></li><li><a href="magazine.html">Magazine SDI</a></li></ul></div>
<div><h3>Accompagnement</h3><ul><li><a href="investir.html">Investir avec SDI</a></li><li><a href="diaspora.html">Espace Diaspora</a></li><li><a href="proprietaires.html">Propriétaires fonciers</a></li><li><a href="methode.html">Notre méthode</a></li><li><a href="methode.html#transparence">Engagement transparence</a></li></ul></div>
<div><h3>Contact</h3><ul><li>Dakar, Sénégal</li><li><a href="contact.html">Formulaire de contact</a></li><li><a href="contact.html#faq">Questions fréquentes</a></li><li>FR · EN (en préparation)</li></ul></div>
</div><div class="base"><span>© 2026 Sène Développement Immobilier. Les réalisations sont présentées exclusivement avec des images authentiques.</span><span>Site conçu par <a href="https://dalaltechnologies.com">Dalal Technologies</a></span></div></div></footer>'''

def page(fn, title, desc, cur, body, inner=True):
    doc = f'''<!DOCTYPE html>
<html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="claude:search" content="Site web bilingue en préparation de Sène Développement Immobilier, promoteur immobilier familial à Dakar. Pages d'accueil, histoire, expertise, réalisations, projets, investissement, diaspora et contact, dans un style architectural crépusculaire bleu nuit et or.">
<meta name="description" content="{html.escape(desc)}">
<link rel="icon" href="assets/favicon-32.png"><link rel="apple-touch-icon" href="assets/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,500;0,600;1,500;1,600&family=Jost:wght@400;500&display=swap" rel="stylesheet">
<link rel="stylesheet" href="css/sdi.css"></head><body>
{header(cur, inner)}
{body}
{FOOT}
<script src="js/site.js"></script></body></html>'''
    open(os.path.join(OUT, fn), "w").write(doc)

def phero(eyebrow, h1, lede, cta="", img="dakar-corniche", alt="Photo d'illustration"):
    return f'''<section class="hero page-hero"><img class="pic" src="assets/{img}.jpg" alt="{alt}"><div class="shade"></div>
<div class="copy"><div class="eyebrow l">{eyebrow}</div><h1 style="margin-top:14px">{h1}</h1><p class="lede">{lede}</p>{cta}</div></section>'''

def ul(items): return '<ul class="list">' + "".join(f"<li>{i}</li>" for i in items) + "</ul>"

ELEV = '''<svg class="elev" viewBox="0 0 600 520" preserveAspectRatio="xMidYMax meet" aria-hidden="true"><g fill="none" stroke="#D9A93A" stroke-width="1.2" opacity=".85"><path d="M60 500h500"/><path d="M110 500V150h300v350M410 500V250h110v250"/><path d="M90 150h340M395 250h145"/><path d="M110 240h300M110 330h300M110 420h300M410 330h110M410 420h110"/><path d="M140 170h60v50h-60zM230 170h60v50h-60zM320 170h60v50h-60zM140 260h60v50h-60zM230 260h60v50h-60zM320 260h60v50h-60zM140 350h60v50h-60zM230 350h60v50h-60zM320 350h60v50h-60zM435 270h60v40h-60zM435 350h60v50h-60z"/><path d="M230 440h60v60M260 440v60"/><path d="M300 150V90M300 90l-8 14M300 90l8 14" opacity=".6"/></g><g stroke="#ffffff" stroke-width=".6" opacity=".35" fill="none"><path d="M40 500V120M30 150h20M30 240h20M30 330h20M30 420h20"/><path d="M110 515h410M110 508v14M410 508v14M520 508v14"/></g><g font-family="Jost,sans-serif" font-size="11" fill="#ffffff" opacity=".55" letter-spacing="2"><text x="44" y="112">R+3</text><text x="230" y="535">ÉLÉVATION</text></g></svg>'''
def slot(label, dark=True, ratio="2/1", extra=""):
    cls = "ph dark" if dark else "ph"
    return f'<div class="{cls}" role="img" aria-label="{label}" style="aspect-ratio:{ratio};{extra}"><svg viewBox="0 0 120 60" aria-hidden="true"><g fill="none" stroke="#C99A2E" stroke-width=".8"><path d="M10 54h100M30 54V18h40v36M70 54V30h22v24M24 18h52M30 30h40M30 42h40M70 42h22"/></g></svg><span>{label}</span></div>'

ICONS = {
 "compass": '<svg width="34" height="38" viewBox="0 0 36 40" aria-hidden="true"><g fill="none" stroke="#B98718" stroke-width="1.6"><circle cx="18" cy="6" r="3"/><path d="M16.5 9 6 38M19.5 9 30 38M9 26c6 4 12 4 18 0"/></g></svg>',
 "layers": '<svg width="40" height="36" viewBox="0 0 44 40" aria-hidden="true"><g fill="none" stroke="#B98718" stroke-width="1.6"><path d="M22 4 41 13 22 22 3 13Z"/><path d="M3 20l19 9 19-9M3 27l19 9 19-9"/></g></svg>',
 "plot": '<svg width="38" height="38" viewBox="0 0 40 40" aria-hidden="true"><g fill="none" stroke="#B98718" stroke-width="1.6"><path d="M4 8h32v28H4z"/><path d="M4 20h18v16M22 8v12h14M12 8v12"/><circle cx="29" cy="28" r="3"/></g></svg>',
 "chart": '<svg width="38" height="34" viewBox="0 0 42 36" aria-hidden="true"><g fill="none" stroke="#B98718" stroke-width="1.6"><path d="M3 34V24h6v10M13 34V20h6v14M23 34V15h6v19M33 34V9h6v25"/><path d="M4 18 16 11 24 13 37 3M31 3h6v6"/></g></svg>',
}
LAUREL_L = '<svg width="13" height="34" viewBox="0 0 14 36" aria-hidden="true"><path d="M12 2C3 10 3 26 12 34M9 8l-5-1M7 14H2M7 20l-5 1M8 26l-4 3" fill="none" stroke="#B98718" stroke-width="1.4"/></svg>'
LAUREL_R = '<svg width="13" height="34" viewBox="0 0 14 36" aria-hidden="true"><path d="M2 2c9 8 9 24 0 32M5 8l5-1M7 14h5M7 20l5 1M6 26l4 3" fill="none" stroke="#B98718" stroke-width="1.4"/></svg>'
SKETCH = '<svg class="sketch" viewBox="0 0 700 300" preserveAspectRatio="xMaxYMid slice" aria-hidden="true"><g fill="none" stroke="#E2D3BC" stroke-width=".8"><path d="M380 30h260v240H380zM400 50h90v70h-90zM510 50h110v130H510zM400 140h90v110h-90zM360 80h320M450 0v300M580 0v300"/><circle cx="580" cy="150" r="70"/></g></svg>'

# ---------------- HOME ----------------
home = f'''<section class="hero"><img class="pic" src="assets/dakar-corniche.jpg" alt="Vue aérienne de Dakar et de la Corniche"><div class="shade"></div>
<ol class="idx" aria-hidden="true"><li>01</li><li>02</li><li>03</li><li>04</li><li>05</li><li>06</li></ol>
<div class="copy"><div class="eyebrow l">Dakar — Sénégal — Patrimoine &amp; Développement</div>
<h1>L'architecture<br>d'un <i>héritage</i>.</h1>
<p class="lede">Nous transformons le potentiel foncier en lieux de vie contemporains, durables et porteurs de valeur.</p>
<div class="cta"><a class="btn btn-gold" href="histoire.html">Découvrez notre vision {A}</a><a class="btn btn-line" href="investir.html">Investir avec SDI {A}</a><a class="link" href="contact.html">Parlez-nous de votre projet {A}</a></div></div>
</section>

<section class="feats" aria-label="Nos compétences">
<div class="feat">{LAUREL_L}<span class="num">59<sup>+</sup></span>{LAUREL_R}<span>Années<br>d'expertise familiale</span></div>
<div class="feat">{ICONS["compass"]}<span>Conception<br>&amp; développement</span></div>
<div class="feat">{ICONS["layers"]}<span>Construction<br>&amp; réalisation</span></div>
<div class="feat">{ICONS["plot"]}<span>Expertise &amp;<br>aménagement foncier</span></div>
<div class="feat">{ICONS["chart"]}<span>Investissement<br>&amp; valorisation</span></div>
</section>

<section class="white band" style="padding-block:56px"><div class="wrap cols">
<p class="lead">Forte d'un héritage familial de plus de 59 ans d'expérience, Sène Développement Immobilier réunit expertise foncière, créativité architecturale, maîtrise de la construction et vision internationale.</p>
<div class="prose"><p>Promotion immobilière, expertise et évaluation, conception et construction, aménagement et morcellement, assistance dans les litiges fonciers : SDI accompagne l'ensemble du cycle de vie de l'immobilier, du terrain lui-même jusqu'au patrimoine transmis aux générations futures.</p><p style="margin-top:18px"><a class="link" href="expertise.html">Nos domaines d'expertise {A}</a></p></div>
</div></section>

<section class="split">
<div class="panel sky"><img src="assets/dakar-plateau.jpg" alt="Vue aérienne de Dakar, photo d'illustration"><span class="prov">Dakar — photo d'illustration</span><div class="in">
<div class="eyebrow l">Nos réalisations parlent pour nous</div><h2>Résidence <i>Yoff</i></h2>
<p style="font-family:'Cormorant Garamond',serif;font-size:20px;line-height:1.25">Moins de 150 m².<br>Une autre façon de voir grand.</p>
<p style="max-width:330px">Découvrez comment notre famille a transformé une parcelle de moins de 150 m² à Yoff en une résidence contemporaine R+3, alliant optimisation de l'espace, confort et élégance architecturale.</p>
<a class="link g" href="realisations.html">Explorer la résidence Yoff {A}</a></div></div>
<div class="panel paper">{SKETCH}<div class="archive">Emplacement réservé : photographie d'archive authentique de Magaye Sène, à fournir par la famille.</div><div class="in" style="max-width:56%">
<div class="eyebrow">Notre histoire</div><h2>Un savoir-faire familial transmis et renouvelé.</h2>
<p>De l'expertise de Magaye Sène à l'ambition d'une nouvelle génération, SDI incarne la continuité d'un engagement familial : comprendre le foncier, concevoir avec intelligence, construire avec exigence et transmettre un patrimoine durable.</p>
<p>Notre approche associe l'expérience du terrain, la maîtrise technique et les outils modernes de gestion et de communication pour accompagner chaque projet avec rigueur.</p>
<a class="link" href="histoire.html">Découvrir notre héritage {A}</a></div></div>
</section>

<section class="navy band" style="padding-block:56px"><div class="wrap proj">
<div><div class="eyebrow l rule-title">Nos projets</div><h2 style="font-size:clamp(32px,3vw,40px);margin-top:12px">Des projets qui façonnent le Dakar de demain.</h2>
<p style="margin-top:14px;color:#C9D2DA;font-size:15px;max-width:400px">Notre ambition est de transformer les propriétés sous-exploitées et les terrains à fort potentiel en programmes immobiliers adaptés aux besoins d'aujourd'hui et aux aspirations des générations futures.</p>
<p style="margin-top:16px"><a class="link g" href="projets.html" style="color:#fff">Découvrir nos projets {A}</a></p></div>
<a class="card" href="projets.html#liberte-6"><span class="thumb"><img src="assets/plans-chantier.jpg" alt="Photo d'illustration, non contractuelle"></span><span class="meta"><h3>Résidence<br>Liberté 6</h3><span style="display:flex;justify-content:space-between;align-items:center"><span class="tag">En étude</span>{CIRC}</span></span></a>
<a class="card" href="projets.html#futurs"><span class="thumb"><img src="assets/lotissement-aerien.jpg" alt="Terrain en cours d'aménagement, photo d'illustration"></span><span class="meta"><h3>Nos futurs<br>développements</h3><span style="display:flex;justify-content:space-between;align-items:center"><span class="tag">À venir</span>{CIRC}</span></span></a>
</div></section>

<section class="paper band"><div class="wrap">
<div class="head"><div class="eyebrow">Bâtissons ensemble</div><h2>Votre patrimoine mérite une vision.</h2><p>Que vous soyez propriétaire foncier, membre de la diaspora, acquéreur ou investisseur, SDI vous accompagne dans la concrétisation de vos ambitions immobilières.</p></div>
<div class="aud">
<a href="proprietaires.html"><h3>Propriétaire foncier</h3><p>Révéler le potentiel d'un terrain, d'une ancienne maison ou d'une propriété familiale.</p><span class="go">Proposer un terrain →</span></a>
<a href="diaspora.html"><h3>Membre de la diaspora</h3><p>Construire, acheter ou valoriser un bien au Sénégal depuis l'étranger.</p><span class="go">Espace Diaspora →</span></a>
<a href="projets.html"><h3>Acquéreur</h3><p>Suivre nos futurs programmes résidentiels et leurs conditions d'acquisition.</p><span class="go">Nos projets →</span></a>
<a href="investir.html"><h3>Investisseur</h3><p>Échanger sur des partenariats de développement dans un cadre clairement défini.</p><span class="go">Investir avec SDI →</span></a>
</div></div></section>'''
page("index.html", "SDI – Promoteur immobilier et expertise foncière au Sénégal",
     "Sène Développement Immobilier : promotion immobilière, construction, expertise foncière, aménagement, morcellement et accompagnement des investisseurs au Sénégal.",
     "index.html", home, inner=False)

# ---------------- HISTOIRE ----------------
hist = phero("Notre histoire", "Un héritage familial.<br>Une <i>ambition</i> collective.", "L'expertise d'une famille. L'ambition d'une nouvelle génération.", img="dakar-plateau") + f'''
<section class="paper band"><div class="wrap cols">
<div style="display:flex;flex-direction:column;gap:18px"><div class="slot" style="aspect-ratio:4/5">Emplacement réservé : photographie d'archive authentique de Magaye Sène, à fournir par la famille.</div></div>
<div class="prose">
<p class="lead" style="margin-bottom:22px">L'histoire de Sène Développement Immobilier trouve ses racines dans le parcours professionnel de Magaye Sène, dont plus de 59 années d'expérience dans le domaine immobilier et foncier constituent le socle de notre savoir-faire familial.</p>
<p>Son expérience dans l'évaluation immobilière, la connaissance du foncier, la conception et les activités de géomètre a permis de transmettre à ses enfants une compréhension approfondie des enjeux liés à la propriété, à l'aménagement et à la construction.</p>
<p>Aujourd'hui, une nouvelle génération prolonge cet héritage en y intégrant des compétences complémentaires : conception architecturale, exécution des travaux, gestion foncière, stratégie commerciale, modélisation financière et transformation numérique.</p>
<p>SDI est née de cette volonté de réunir ces compétences au sein d'une même structure.</p>
<p>Notre ambition dépasse la simple construction de bâtiments. Nous souhaitons créer des espaces de vie, valoriser le patrimoine existant et contribuer au développement urbain du Sénégal.</p>
</div></div></section>

<section class="ivory band"><div class="wrap grid2">
<div><div class="eyebrow">L'expérience au service de l'avenir</div><p class="lead" style="margin-top:14px">Nous croyons que la véritable valeur d'un projet immobilier repose sur la qualité de sa conception, la maîtrise de son exécution, la sécurité de ses fondements fonciers et la confiance de ceux qui nous accompagnent.</p><p style="margin-top:16px;color:var(--graphite)">C'est cette philosophie que nous souhaitons transmettre à travers chacun de nos projets.</p></div>
<div><div class="eyebrow">Notre héritage</div>
<div style="margin-top:14px;border-top:1px solid var(--rule);padding:20px 0"><h3 style="font-size:28px">Magaye Sène — <i style="color:var(--gold)">Le pilier de notre savoir-faire</i></h3><p style="margin-top:8px;color:var(--graphite)">Plus de cinq décennies consacrées à l'immobilier, à l'évaluation et à la connaissance du foncier.</p></div>
<div style="border-top:1px solid var(--rule);padding:20px 0;border-bottom:1px solid var(--rule)"><h3 style="font-size:28px">La nouvelle génération — <i style="color:var(--gold)">L'innovation dans la continuité</i></h3><p style="margin-top:8px;color:var(--graphite)">Des compétences complémentaires en conception, construction, aménagement, gestion foncière, développement commercial et stratégie digitale.</p></div>
</div></div></section>

<section class="navy band"><div class="wrap"><div class="head"><div class="eyebrow l">Nos valeurs</div><h2>Ce qui guide chacun de nos projets.</h2></div>
<div class="values">
<div><h3>Intégrité</h3><p>Privilégier des relations professionnelles fondées sur la confiance, la responsabilité et la transparence.</p></div>
<div><h3>Exigence</h3><p>Accorder une attention particulière à la qualité de la conception, des matériaux et de l'exécution.</p></div>
<div><h3>Créativité</h3><p>Révéler le potentiel de chaque terrain et imaginer des solutions adaptées à ses contraintes.</p></div>
<div><h3>Transmission</h3><p>Construire un patrimoine durable et transmettre notre savoir-faire aux générations futures.</p></div>
<div><h3>Innovation</h3><p>Associer l'expérience traditionnelle aux outils modernes de conception, de gestion et de communication.</p></div>
</div></div></section>

<section class="white band"><div class="wrap grid2" style="align-items:center">
<div><div class="eyebrow">Mission</div><p class="lead" style="margin-top:12px">Sécuriser, valoriser et développer le patrimoine immobilier de nos clients à travers des solutions adaptées, une expertise familiale transmise de génération en génération et une approche moderne du développement immobilier.</p></div>
<div><div class="eyebrow">Vision</div><p class="lead" style="margin-top:12px">Devenir un acteur de référence du développement immobilier et foncier au Sénégal, reconnu pour son savoir-faire, sa créativité, sa transparence et sa capacité à accompagner les investisseurs locaux et internationaux.</p></div>
</div></section>'''
page("histoire.html", "Sène Développement Immobilier – Notre héritage familial",
     "L'histoire de SDI : plus de 59 ans d'expérience familiale en immobilier et foncier, portés par une nouvelle génération.", "histoire.html", hist)

# ---------------- EXPERTISE ----------------
POLES = [
 ("promotion", "01", "Promotion immobilière", "Révéler le potentiel. Créer de la valeur.",
  ["SDI développe des projets résidentiels en identifiant des opportunités foncières et immobilières présentant un potentiel de transformation.",
   "Notre ambition est de concevoir des résidences modernes, fonctionnelles et adaptées à l'évolution des modes de vie au Sénégal.",
   "Chaque projet est étudié en fonction de son emplacement, de ses caractéristiques foncières, de son potentiel architectural et de sa viabilité économique."],
  "Nos activités", ["Identification d'opportunités immobilières.", "Acquisition de terrains et de propriétés anciennes.", "Études de faisabilité technique et financière.", "Démolition et redéveloppement immobilier.", "Développement de maisons individuelles.", "Développement d'immeubles résidentiels.", "Commercialisation de logements.", "Partenariats avec propriétaires fonciers et investisseurs."],
  None, ("projets.html", "Découvrir nos programmes immobiliers")),
 ("evaluation", "02", "Expertise et évaluation immobilière", "Comprendre la valeur avant de prendre une décision.",
  ["Une décision immobilière éclairée commence par une compréhension précise du bien, de son environnement et de son potentiel.",
   "SDI s'appuie sur son héritage familial et sa connaissance du marché immobilier sénégalais pour accompagner les particuliers, propriétaires et investisseurs dans l'analyse de leur patrimoine.",
   "Notre objectif est d'apporter des éléments d'analyse permettant à nos clients de prendre leurs décisions avec davantage de visibilité."],
  "Nos prestations", ["Évaluation de maisons et d'immeubles.", "Estimation de terrains.", "Analyse du potentiel de valorisation.", "Études comparatives de biens immobiliers.", "Assistance dans les décisions d'acquisition et de cession.", "Études préliminaires de développement.", "Analyse de la faisabilité immobilière.", "Accompagnement patrimonial."],
  "Les expertises nécessitant une qualification ou un agrément particulier sont réalisées avec les professionnels habilités.", ("contact.html#besoin-evaluation", "Demander une évaluation immobilière")),
 ("construction", "03", "Conception et construction", "De l'idée à la réalité.",
  ["Construire ne consiste pas uniquement à ériger des murs. Il s'agit de comprendre les besoins, d'optimiser l'espace, d'anticiper les usages et de créer un environnement dans lequel il fait bon vivre.",
   "Notre savoir-faire familial associe créativité, sens du détail et expérience de l'exécution.",
   "Nous accordons une importance particulière à la luminosité, à la circulation, à la fonctionnalité et à l'intégration harmonieuse des espaces."],
  "Nos prestations", ["Études de conception.", "Optimisation des surfaces.", "Coordination architecturale.", "Construction de maisons individuelles.", "Construction d'immeubles résidentiels.", "Rénovation et transformation de bâtiments.", "Coordination des études techniques.", "Supervision et suivi des travaux.", "Accompagnement dans le choix des matériaux et des finitions.", "Contrôle des étapes de réalisation."],
  "Les missions réglementées de conception et d'ingénierie sont confiées aux professionnels qualifiés concernés.", ("contact.html#besoin-construction", "Présentez-nous votre projet de construction")),
 ("amenagement", "04", "Aménagement, lotissement et morcellement", "Structurer le foncier. Préparer son avenir.",
  ["La valorisation d'un terrain commence par une organisation adaptée à ses caractéristiques, à sa destination et aux possibilités d'aménagement.",
   "SDI intègre les compétences foncières déjà exercées au sein de notre famille afin d'accompagner les propriétaires dans leurs projets de division, de structuration et de développement.",
   "<b>Aménagement foncier.</b> Nous accompagnons l'étude et l'organisation des terrains destinés à accueillir des projets résidentiels, immobiliers ou patrimoniaux.",
   "<b>Morcellement.</b> Nous accompagnons les propriétaires souhaitant diviser une propriété en plusieurs parcelles, notamment dans le cadre d'une transmission familiale, d'une vente ou d'un projet de développement.",
   "<b>Lotissement.</b> Nous étudions les possibilités d'organisation de terrains en plusieurs lots, en tenant compte des contraintes techniques et administratives applicables."],
  "Nos prestations", ["Analyse de la configuration foncière.", "Études préliminaires d'aménagement.", "Accompagnement au morcellement.", "Organisation et restructuration parcellaire.", "Études de lotissement.", "Coordination des opérations de délimitation et de bornage.", "Accompagnement dans les démarches foncières et administratives.", "Études de valorisation de terrains."],
  "Les opérations soumises à autorisation sont conduites conformément aux procédures applicables et avec les professionnels habilités.", ("contact.html#besoin-amenagement", "Étudier le potentiel de votre terrain")),
 ("litiges", "05", "Assistance et résolution des litiges fonciers", "Protéger votre patrimoine commence par clarifier votre situation foncière.",
  ["Les conflits liés à la propriété, aux limites d'une parcelle, aux documents fonciers ou à une succession peuvent compromettre la réalisation d'un projet immobilier.",
   "Grâce aux compétences déjà exercées au sein de notre famille, SDI accompagne les particuliers et propriétaires dans l'analyse de leurs difficultés foncières et la recherche de solutions adaptées.",
   "<b>Notre démarche.</b> 1. Comprendre votre situation. 2. Examiner les documents disponibles. 3. Identifier les difficultés et les démarches envisageables. 4. Rechercher des solutions amiables lorsque cela est possible. 5. Orienter et accompagner le dossier auprès des professionnels compétents."],
  "Situations accompagnées", ["Contestations de limites parcellaires.", "Conflits entre propriétaires ou occupants.", "Difficultés liées aux documents fonciers.", "Problèmes de morcellement et de délimitation.", "Situations foncières familiales complexes.", "Difficultés de régularisation.", "Désaccords liés à l'occupation ou à l'utilisation d'un terrain.", "Coordination avec les interlocuteurs administratifs et professionnels concernés."],
  "SDI ne se substitue pas aux autorités administratives, aux juridictions, aux avocats ou aux notaires. Les interventions juridiques réglementées sont confiées aux professionnels habilités.", ("contact.html#besoin-litige", "Présenter mon dossier foncier")),
]
POLEIMG = {'promotion': 'construction-echafaudage', 'evaluation': 'plan-foncier', 'construction': 'chantier-suivi', 'amenagement': 'lotissement-aerien', 'litiges': 'reunion-plans'}
chips = "".join(f'<li><a href="#{p[0]}">{p[1]} — {p[2]}</a></li>' for p in POLES)
poles = ""
for pid, n, t, tl, paras, lt, items, note, (bh, bt) in POLES:
    ps = "".join(f'<p>{x}</p>' for x in paras)
    nt = f'<p class="note">{note}</p>' if note else ""
    poles += f'''<article class="pole" id="{pid}"><div class="n">{n}</div>
<div><div class="eyebrow">Pôle {n}</div><h2>{t}</h2><p class="tagline">{tl}</p><div class="prose" style="margin-top:18px">{ps}</div>{nt}<p style="margin-top:22px"><a class="btn btn-dark" href="{bh}">{bt} {A}</a></p></div>
<div><img class="pole-img" src="assets/{POLEIMG[pid]}.jpg" alt="Photo d'illustration"><h3>{lt}</h3>{ul(items)}</div></article>'''
exp = phero("Nos domaines d'expertise", "Une vision <i>globale</i><br>de l'immobilier.", "De l'analyse du foncier à la réalisation d'un programme immobilier, SDI réunit des compétences complémentaires pour accompagner les différentes étapes de votre projet. Notre approche repose sur cinq pôles d'activité.", img="architecte-conception") + f'''
<section class="paper band"><div class="wrap"><ul class="chips" aria-label="Les cinq pôles">{chips}</ul>{poles}</div></section>'''
page("expertise.html", "Expertise, construction, aménagement et litiges fonciers au Sénégal – SDI",
     "Les cinq pôles de SDI : promotion immobilière, expertise et évaluation, conception et construction, aménagement et morcellement, assistance dans les litiges fonciers.", "expertise.html", exp)

# ---------------- RÉALISATIONS ----------------
real = phero("Nos réalisations", "Le savoir-faire<br>prend <i>forme</i>.", "Nos références illustrent les compétences, la créativité et l'expérience technique réunies au sein de notre famille. Chaque réalisation raconte une histoire : celle d'un besoin, d'un terrain, d'une vision et d'un travail collectif.", img="construction-echafaudage") + f'''
<section class="deep band" id="yoff"><div class="wrap">
<div class="eyebrow l">Référence familiale réalisée</div>
<h2 style="font-size:clamp(40px,4.6vw,64px);margin-top:12px">Résidence <i>Yoff</i></h2>
<p class="lead" style="color:#fff;margin-top:10px">Moins de 150 m². Une autre façon de voir grand.</p>
<dl class="facts"><div><dt>Localisation</dt><dd>Yoff, Dakar</dd></div><div><dt>Type</dt><dd>Résidence familiale contemporaine</dd></div><div><dt>Configuration</dt><dd>R+3</dd></div><div><dt>Terrain</dt><dd>Moins de 150 m²</dd></div><div><dt>Statut</dt><dd>Réalisation familiale achevée</dd></div></dl>
<div class="grid2">
<div class="prose"><h3 style="font-size:28px;color:var(--gold-l)">Le défi</h3><p style="margin-top:8px">Concevoir une résidence moderne et confortable sur une parcelle urbaine de superficie limitée, tout en optimisant les volumes, la circulation et la qualité des espaces de vie.</p>
<h3 style="font-size:28px;color:var(--gold-l);margin-top:28px">La conception</h3><p style="margin-top:8px">Le projet a été conçu au sein de la famille avec une volonté affirmée d'exploiter intelligemment le potentiel du terrain.</p><p>L'architecture contemporaine, la disposition des ouvertures, les espaces extérieurs et les jeux de lumière participent à l'identité de la résidence.</p></div>
<div class="prose"><h3 style="font-size:28px;color:var(--gold-l)">La réalisation</h3><p style="margin-top:8px">La coordination et l'exécution du projet ont été assurées par des membres de la famille, mobilisant leur créativité, leur expérience et leur connaissance des travaux de construction.</p><p>Une attention particulière a été portée aux finitions intérieures, à l'éclairage architectural et à la cohérence entre la conception initiale et le résultat final.</p>
<h3 style="font-size:28px;color:var(--gold-l);margin-top:28px">Le résultat</h3><p style="margin-top:8px">Une résidence contemporaine qui démontre qu'une superficie foncière limitée peut devenir le point de départ d'un projet architectural ambitieux.</p></div>
</div></div></section>

<section class="paper band"><div class="wrap">
<div class="head"><div class="eyebrow">Du trait à la réalité</div><h2>La conception initiale, les détails, le résultat.</h2><p>Découvrez la conception initiale, les détails architecturaux et le résultat obtenu à travers les véritables images et vidéos du projet.</p></div>
<div class="grid3"><div class="slot">Rendu architectural original — à fournir</div><div class="slot">Photo réelle, même angle — à fournir</div><div class="slot">Vidéo du projet — à fournir</div><div class="slot">Détail intérieur — à fournir</div><div class="slot">Façade et éclairage — à fournir</div><div class="slot">Espaces extérieurs — à fournir</div></div>
<p class="notice" style="margin-top:28px">Cette résidence constitue une référence technique familiale réalisée par des membres de l'équipe fondatrice de SDI. La galerie et la vidéo seront publiées avec les images authentiques du projet.</p>
<p style="margin-top:24px"><a class="btn btn-dark" href="contact.html#besoin-construction">Discuter d'un projet similaire {A}</a></p>
</div></section>'''
page("realisations.html", "Résidence Yoff R+3 – Savoir-faire architectural familial", "La Résidence Yoff : une résidence familiale R+3 sur moins de 150 m² à Dakar, conçue et réalisée par des membres de la famille fondatrice de SDI.", "realisations.html", real)

# ---------------- PROJETS ----------------
proj = phero("Nos projets et programmes", "Imaginer les lieux<br>de vie de <i>demain</i>.", "SDI ambitionne de développer des programmes résidentiels qui répondent aux enjeux d'optimisation foncière, de qualité architecturale et d'évolution des besoins immobiliers au Sénégal.", img="lotissement-aerien") + f'''
<section class="white band"><div class="wrap cols"><p class="lead">Notre stratégie repose notamment sur l'identification de propriétés anciennes et de terrains dont le potentiel peut être révélé à travers de nouveaux projets.</p><div></div></div></section>
<section class="navy band" id="liberte-6"><div class="wrap cols">
<figure style="margin:0;position:relative"><img src="assets/plans-chantier.jpg" alt="Photo d'illustration, non contractuelle" style="width:100%;aspect-ratio:4/3;object-fit:cover"><figcaption style="font-size:12.5px;color:#9AA8B5;margin-top:10px">Photo d'illustration — non contractuelle. Les plans définitifs seront publiés après validation.</figcaption></figure>
<div><span class="tag">Projet en cours d'étude</span><h2 style="font-size:clamp(36px,4vw,54px);margin-top:16px">Résidence <i>Liberté 6</i></h2><p class="lead" style="color:#fff;margin-top:8px">Un nouveau chapitre de notre héritage.</p>
<div class="prose" style="margin-top:18px"><p>Envisagé sur une propriété familiale située à Liberté 6, Dakar, ce projet traduit notre ambition de transformer un patrimoine existant en une résidence contemporaine à forte valeur d'usage.</p><p>Le programme fait actuellement l'objet de réflexions architecturales, techniques et financières.</p><p>Notre objectif est d'étudier une solution résidentielle conciliant confort, optimisation des espaces, qualité de construction et valorisation du patrimoine.</p></div>
<p class="notice" style="margin-top:20px">La configuration définitive, les surfaces, les disponibilités, les prix et le calendrier seront communiqués après validation.</p>
<p style="margin-top:22px"><a class="btn btn-gold" href="contact.html#besoin-achat">Être informé de l'évolution du projet {A}</a></p></div>
</div></section>
<section class="paper band" id="futurs"><div class="wrap cols">
<div><div class="eyebrow">Nos futurs développements</div><h2 style="font-size:clamp(32px,3.4vw,46px);margin-top:12px">Votre propriété pourrait être notre prochain chapitre.</h2></div>
<div class="prose"><p>Nous étudions une stratégie de développement immobilier fondée sur la transformation de propriétés existantes dans les quartiers de Dakar présentant un potentiel de valorisation.</p><p>Vous possédez un terrain ou une propriété ancienne ? Vous souhaitez explorer une opportunité de développement ?</p><p style="margin-top:22px"><a class="btn btn-dark" href="proprietaires.html">Échangeons sur votre projet {A}</a></p></div>
</div></section>'''
page("projets.html", "Projets et programmes immobiliers à Dakar – SDI", "Les projets de SDI : la Résidence Liberté 6, en cours d'étude, et nos futurs développements à Dakar.", "projets.html", proj)

# ---------------- INVESTIR ----------------
inv = phero("Investir avec SDI", "Investir dans une vision.<br>Construire une <i>valeur durable</i>.", "Le Sénégal représente pour de nombreux investisseurs et membres de la diaspora une opportunité de développer un patrimoine immobilier et de participer à des projets ancrés dans l'économie locale.", f'<div class="cta"><a class="btn btn-gold" href="contact.html#besoin-investissement">Organiser un entretien confidentiel {A}</a></div>', img="dakar-plateau") + f'''
<section class="paper band"><div class="wrap cols">
<div><p class="lead">SDI souhaite construire des relations durables avec des partenaires qui partagent notre vision du développement immobilier : une approche structurée, transparente et fondée sur l'analyse de chaque projet.</p></div>
<div><h3 class="eyebrow" style="font-family:Jost;margin-bottom:12px">Nos interlocuteurs</h3>{ul(["Investisseurs privés.","Sénégalais de la diaspora.","Partenaires financiers.","Entreprises et investisseurs institutionnels.","Propriétaires fonciers.","Partenaires techniques et commerciaux."])}</div>
</div></section>
<section class="navy band"><div class="wrap"><div class="head"><div class="eyebrow l">Les opportunités de collaboration</div><h2>Quatre manières de bâtir ensemble.</h2></div>
<div class="values four">
<div><h3>Acquisition immobilière</h3><p>Découvrir nos futurs programmes résidentiels et étudier les possibilités d'acquisition.</p></div>
<div><h3>Partenariats de développement</h3><p>Explorer des projets immobiliers à travers des modèles de collaboration adaptés aux caractéristiques de chaque opération.</p></div>
<div><h3>Valorisation foncière</h3><p>Identifier des possibilités de transformation et de développement de propriétés existantes.</p></div>
<div><h3>Investissement stratégique</h3><p>Échanger sur les futures opportunités de développement de SDI, sous réserve des études, validations et cadres juridiques applicables.</p></div>
</div></div></section>
<section class="white band"><div class="wrap cols">
<div><div class="eyebrow">Une approche fondée sur la transparence</div><h2 style="font-size:clamp(30px,3vw,42px);margin-top:12px">Comprendre avant de décider.</h2></div>
<div class="prose"><p>Notre ambition est de permettre à nos partenaires de comprendre les caractéristiques techniques, financières et commerciales des projets avant toute prise de décision.</p><p>Chaque collaboration doit reposer sur un cadre clairement défini, une documentation adaptée et une analyse des risques.</p>
<p style="margin-top:22px"><a class="btn btn-dark" href="contact.html#besoin-investissement">Organiser un entretien confidentiel {A}</a></p>
<p class="notice" style="margin-top:22px">Cette page présente des possibilités de collaboration et ne constitue ni une offre publique d'investissement ni une garantie de rendement.</p></div>
</div></section>'''
page("investir.html", "Investir dans l'immobilier au Sénégal – SDI", "Découvrez les possibilités de partenariat et de développement immobilier avec SDI, entreprise familiale sénégalaise à vision internationale.", "investir.html", inv)

# ---------------- DIASPORA ----------------
dia = phero("Espace Diaspora", "Votre avenir au Sénégal<br>commence <i>ici</i>.", "Vivre à l'étranger ne devrait pas constituer un obstacle à la réalisation d'un projet immobilier au Sénégal.", img="dakar-corniche") + f'''
<section class="paper band"><div class="wrap cols">
<div class="prose"><p class="lead">Nous comprenons les préoccupations liées à la distance : disponibilité des informations, suivi des travaux, compréhension des documents et confiance dans les interlocuteurs locaux.</p><p style="margin-top:18px">SDI souhaite proposer un accompagnement adapté aux Sénégalais établis à l'étranger ainsi qu'aux investisseurs internationaux.</p></div>
<div><h3 class="eyebrow" style="font-family:Jost;margin-bottom:12px">Vous souhaitez</h3>{ul(["Construire une résidence familiale au Sénégal.","Acheter un appartement.","Préparer votre retour au pays.","Valoriser un terrain familial.","Résoudre une difficulté foncière.","Étudier un investissement locatif.","Développer un projet immobilier à distance."])}</div>
</div></section>
<section class="navy band"><div class="wrap grid2">
<div><div class="eyebrow l">Notre accompagnement</div><p class="lead" style="color:#fff;margin-top:12px">Un interlocuteur identifié, une communication structurée, des informations adaptées à votre projet et un suivi des différentes étapes selon la nature de votre engagement.</p></div>
<div class="prose"><p>Notre ambition est d'intégrer progressivement des outils numériques permettant aux clients de suivre leurs projets, de consulter leurs documents et de recevoir des comptes rendus à distance.</p><p class="notice" style="margin-top:18px">Ces outils sont en préparation et ne sont pas encore disponibles.</p></div>
</div></section>
<section class="white band"><div class="wrap cols" style="align-items:center">
<h2 style="font-size:clamp(34px,3.6vw,50px)">Le Sénégal reste <i style="color:var(--gold)">à votre portée</i>.</h2>
<div class="prose"><p>Que vous résidiez en France, au Canada, aux États-Unis, en Italie, en Espagne ou ailleurs dans le monde, échangeons sur vos ambitions immobilières.</p><p style="margin-top:22px"><a class="btn btn-dark" href="contact.html#besoin-achat">Planifier une consultation à distance {A}</a></p></div>
</div></section>'''
page("diaspora.html", "Immobilier au Sénégal pour la diaspora – SDI", "Vous vivez à l'étranger et souhaitez construire, acheter ou valoriser un bien immobilier au Sénégal ? Découvrez l'accompagnement diaspora de SDI.", "", dia)

# ---------------- PROPRIÉTAIRES ----------------
pro = phero("Propriétaires fonciers", "Votre terrain peut devenir<br>bien plus qu'un <i>terrain</i>.", "Vous possédez une ancienne maison, un terrain non exploité ou une propriété familiale dont vous souhaitez révéler le potentiel ?", img="geometre-coucher") + f'''
<section class="paper band"><div class="wrap cols">
<div class="prose"><p class="lead">SDI étudie les possibilités de transformation et de valorisation immobilière adaptées à votre situation.</p><p style="margin-top:18px">Chaque proposition est étudiée individuellement, en fonction des caractéristiques du bien, de sa situation foncière et de sa faisabilité.</p><p style="margin-top:24px"><a class="btn btn-dark" href="contact.html#besoin-vente">Proposer un terrain ou une propriété {A}</a></p></div>
<div><img class="pole-img" src="assets/station-totale.jpg" alt="Station totale sur un terrain, photo d'illustration"><h3 class="eyebrow" style="font-family:Jost;margin-bottom:12px">Plusieurs possibilités peuvent être étudiées</h3>{ul(["Vente de votre propriété.","Aménagement ou morcellement.","Démolition et reconstruction.","Développement d'une résidence.","Partenariat de développement immobilier.","Valorisation et transmission du patrimoine familial."])}</div>
</div></section>'''
page("proprietaires.html", "Valorisation et vente de terrains à Dakar – SDI", "Propriétaires : SDI étudie la vente, l'aménagement, le morcellement ou le développement de votre terrain ou propriété à Dakar.", "", pro)

# ---------------- MÉTHODE ----------------
steps = [("01","Écouter et comprendre","Identifier vos besoins, vos objectifs, votre budget et les contraintes de votre projet."),("02","Analyser","Étudier le terrain, les documents, l'environnement et les possibilités techniques."),("03","Concevoir","Définir une approche adaptée, cohérente avec les besoins et le potentiel du projet."),("04","Planifier","Structurer les étapes, les ressources, le budget et les responsabilités."),("05","Réaliser","Coordonner les intervenants et suivre les différentes étapes d'exécution."),("06","Transmettre","Accompagner la finalisation du projet et favoriser une gestion durable du patrimoine créé.")]
met = phero("Notre méthode", "Chaque projet commence<br>par les <i>bonnes questions</i>.", "Six étapes pour conduire un projet immobilier avec rigueur, de la première écoute à la transmission du patrimoine.", img="plans-chantier") + f'''
<section class="paper band"><div class="wrap"><div class="steps">{"".join(f"<div><b>{n}</b><h3>{t}</h3><p>{d}</p></div>" for n,t,d in steps)}</div></div></section>
<section class="navy band" id="transparence"><div class="wrap cols">
<div><div class="eyebrow l">Notre engagement transparence</div><h2 style="font-size:clamp(32px,3.4vw,46px);margin-top:12px">La confiance se construit à chaque étape.</h2><p style="margin-top:16px;color:#C9D2DA">Nous croyons que la qualité d'un projet immobilier se mesure autant à son résultat qu'à la manière dont il est conduit.</p></div>
<div><h3 class="eyebrow l" style="font-family:Jost;margin-bottom:12px">Notre démarche privilégie</h3>{ul(["Une communication claire.","La définition des responsabilités.","La traçabilité des informations.","La documentation des étapes importantes.","Le suivi des travaux.","Une présentation réaliste des contraintes et des possibilités."])}
<p class="notice" style="margin-top:20px">Les futurs espaces clients et investisseurs de SDI permettront un accès sécurisé aux informations des projets concernés. Ils ne sont pas encore disponibles.</p></div>
</div></section>'''
page("methode.html", "Notre méthode et engagement transparence – SDI", "La méthode SDI en six étapes et notre engagement de transparence dans la conduite des projets immobiliers.", "", met)

# ---------------- MAGAZINE ----------------
topics = ["Comment préparer un projet immobilier au Sénégal depuis l'étranger ?","Morcellement d'un terrain : comprendre les étapes essentielles.","Comment optimiser une petite parcelle urbaine ?","Litiges fonciers : pourquoi l'analyse documentaire est essentielle.","Comment valoriser une ancienne maison familiale à Dakar ?","Les points à étudier avant d'acquérir un terrain.","Pourquoi faire évaluer un bien immobilier ?","Construire au Sénégal : de la conception à la réalisation.","Comment préparer un projet de transmission immobilière familiale ?","Résidence Yoff : les enseignements d'un projet R+3 sur moins de 150 m²."]
cats = ["Immobilier et patrimoine","Architecture et construction","Foncier et aménagement","Investissement et diaspora","Actualités SDI","Journal des réalisations"]
mag = phero("Magazine SDI", "Comprendre. Découvrir.<br><i>Construire</i>.", "Retrouvez nos analyses, conseils et réflexions consacrés à l'immobilier, à la construction, à l'aménagement et au foncier au Sénégal.", img="geometres-terrain") + f'''
<section class="paper band"><div class="wrap">
<ul class="chips" aria-label="Catégories">{"".join(f"<li><a>{c}</a></li>" for c in cats).replace("<a>",'<a href="#a-paraitre">')}</ul>
<div class="head" id="a-paraitre"><div class="eyebrow">À paraître</div><h2>Nos premiers sujets.</h2><p>Les articles seront publiés après relecture et validation par les professionnels concernés.</p></div>
<div class="steps">{"".join(f"<div><b>{i+1:02d}</b><h3 style='font-size:23px'>{t}</h3><p><span class='tag' style='color:var(--gold)'>Bientôt</span></p></div>" for i,t in enumerate(topics))}</div>
</div></section>'''
page("magazine.html", "Magazine SDI – Immobilier, construction et foncier au Sénégal", "Analyses et conseils de SDI sur l'immobilier, la construction, l'aménagement et le foncier au Sénégal.", "magazine.html", mag)

# ---------------- CONTACT ----------------
needs = [("achat","Achat immobilier"),("promotion","Promotion immobilière"),("construction","Conception et construction"),("evaluation","Expertise et évaluation"),("amenagement","Aménagement foncier"),("morcellement","Morcellement"),("lotissement","Lotissement"),("litige","Litige foncier"),("vente","Vente de terrain ou de propriété"),("investissement","Investissement et partenariat"),("autre","Autre demande")]
faq = [("SDI accompagne-t-elle les Sénégalais vivant à l'étranger ?","Oui. L'accompagnement de la diaspora constitue l'un des axes de développement de SDI."),("Puis-je vous confier un projet de construction ?","Vous pouvez nous présenter votre projet afin que nous étudiions vos besoins, votre terrain et les possibilités de réalisation."),("Proposez-vous des services de morcellement ?","Oui. Le morcellement, l'aménagement et l'accompagnement foncier font partie des domaines d'activité de SDI."),("Pouvez-vous m'aider concernant un litige foncier ?","Nous pouvons examiner votre situation, identifier les démarches envisageables et vous accompagner dans la recherche de solutions avec les interlocuteurs compétents."),("Puis-je proposer mon terrain à SDI ?","Oui. Nous étudions les propriétés présentant un potentiel d'acquisition, de valorisation ou de partenariat immobilier."),("Vos futurs appartements sont-ils déjà disponibles à la vente ?","Les disponibilités seront communiquées après validation officielle de chaque programme."),("Puis-je investir dans un projet SDI ?","Vous pouvez nous contacter pour présenter vos objectifs et étudier les possibilités de collaboration dans un cadre adapté."),("Puis-je obtenir une estimation de mon bien ?","Vous pouvez transmettre les caractéristiques de votre propriété afin que nous déterminions les conditions d'une prestation d'évaluation.")]
con = phero("Contact", "Donnons forme à<br>votre <i>ambition</i>.", "Vous avez un projet immobilier, une question foncière ou une proposition de partenariat ? Présentez-nous votre situation afin que nous puissions identifier les possibilités d'accompagnement.", img="chantier-suivi") + f'''
<section class="paper band"><div class="wrap cols">
<div><div class="eyebrow">Sélectionnez votre besoin</div><h2 style="font-size:clamp(30px,3vw,40px);margin-top:12px">Présentez-nous votre situation.</h2>
<p class="notice" style="margin-top:22px">Pour les dossiers fonciers, ne joignez aucun document sensible à ce formulaire. Nous vous indiquerons un moyen sécurisé de les transmettre si nécessaire.</p></div>
<form class="form" id="contact" name="contact-sdi" method="POST" data-netlify="true" netlify-honeypot="site-web" novalidate>
<input type="hidden" name="form-name" value="contact-sdi"><p hidden><label>Ne pas remplir<input name="site-web"></label></p>
<fieldset class="full" style="border:0;padding:0;margin:0"><legend style="font-size:13.5px;font-weight:500;margin-bottom:10px">Votre besoin</legend><div class="needs">{"".join(f'<label><input type="checkbox" name="besoin" value="{t}" data-k="{v}">{t}</label>' for v,t in needs)}</div></fieldset>
<label>Nom et prénom<input name="nom" autocomplete="name" required></label>
<label>Pays de résidence<input name="pays" autocomplete="country-name" required></label>
<label>Adresse e-mail<input type="email" name="email" autocomplete="email" required></label>
<label>Téléphone / WhatsApp<input type="tel" name="tel" autocomplete="tel"></label>
<label class="full">Localisation du projet<input name="lieu" placeholder="Quartier, ville"></label>
<label class="full">Description de votre besoin<textarea name="message" required></textarea></label>
<label>Budget indicatif (facultatif)<input name="budget"></label>
<label>Horizon du projet<select name="horizon"><option value="">Choisir</option><option>Moins de 6 mois</option><option>6 à 12 mois</option><option>12 mois et plus</option></select></label>
<label class="full">Moyen de contact préféré<select name="contact"><option value="">Choisir</option><option>E-mail</option><option>Téléphone</option><option>WhatsApp</option><option>Visioconférence</option></select></label>
<div class="full"><button class="btn btn-dark" type="submit">Envoyer ma demande {A}</button></div>
<p class="formmsg" id="formmsg" role="status" aria-live="polite"></p>
</form></div></section>
<section class="white band" id="faq"><div class="wrap cols"><div><div class="eyebrow">FAQ</div><h2 style="font-size:clamp(30px,3vw,42px);margin-top:12px">Questions fréquentes.</h2></div>
<div>{"".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q,a in faq)}</div></div></section>'''
page("contact.html", "Contacter Sène Développement Immobilier – Dakar", "Présentez votre projet immobilier, votre question foncière ou votre proposition de partenariat à Sène Développement Immobilier.", "", con)
print("ok")
