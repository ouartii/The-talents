#!/usr/bin/env python3
"""Static site generator for Zwemschool The Talents.
python3 build.py            -> preview build in ./site   (flat .html files, relative links)
python3 build.py prod       -> production build in ./dist (/slug/ URLs like the current WordPress site)
"""
import json, os, shutil, sys, html as H

MODE = sys.argv[1] if len(sys.argv) > 1 else "preview"
ROOT = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(ROOT, "site")
OUT = SRC if MODE == "preview" else os.path.join(ROOT, "dist")
DOMAIN = "https://the-talents.nl"
PHONE, PHONE_H, MAIL = "+31627088616", "06 27 088 616", "info@the-talents.nl"
ADDR = "Snelliuslaan 1, 1171 CZ Badhoevedorp"
FB = "https://www.facebook.com/p/Zwemschool-The-Talents-100063959853827/"
IG = "https://www.instagram.com/zwemschool_the_talents/"
WA = "https://wa.me/31627088616"
REVIEWS = "https://www.google.com/search?q=reviews+voor+zwemschool+the+talents"

def L(slug, anchor=""):
    a = f"#{anchor}" if anchor else ""
    if MODE == "preview":
        return ("index.html" if slug == "home" else f"{slug}.html") + a
    return ("/" if slug == "home" else f"/{slug}/") + a

def A(p):  # asset path
    return p if MODE == "preview" else "/" + p

def e(s): return H.escape(s, quote=True)

# ---------------------------------------------------------------- icons
I = {
 "arr":'<path d="M5 12h14M13 6l6 6-6 6"/>',
 "left":'<path d="M19 12H5M11 6l-6 6 6 6"/>',
 "down":'<path d="M6 9l6 6 6-6"/>',
 "phone":'<path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1 1 .4 1.9.7 2.8a2 2 0 0 1-.5 2.1L8 9.9a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.8.7a2 2 0 0 1 1.7 2z"/>',
 "mail":'<rect x="2" y="4" width="20" height="16" rx="3"/><path d="M22 7l-10 6L2 7"/>',
 "pin":'<path d="M20 10c0 6-8 12-8 12s-8-6-8-12a8 8 0 0 1 16 0z"/><circle cx="12" cy="10" r="3"/>',
 "menu":'<path d="M4 7h16M4 12h16M4 17h16"/>',
 "x":'<path d="M6 6l12 12M18 6L6 18"/>',
 "clock":'<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
 "cal":'<rect x="3" y="4" width="18" height="18" rx="3"/><path d="M16 2v4M8 2v4M3 10h18"/>',
 "info":'<circle cx="12" cy="12" r="9"/><path d="M12 16v-4M12 8h.01"/>',
 "dl":'<path d="M12 3v12M7 10l5 5 5-5M5 21h14"/>',
 "ext":'<path d="M14 4h6v6M20 4l-9 9M18 14v5a1 1 0 0 1-1 1H5a1 1 0 0 1-1-1V7a1 1 0 0 1 1-1h5"/>',
 "wave":'<path d="M2 12c2.5-3 5-3 7.5 0s5 3 7.5 0 3.5-2 5-1"/><path d="M2 18c2.5-3 5-3 7.5 0s5 3 7.5 0 3.5-2 5-1"/>',
 "star":'<path d="M12 3l2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1L3.2 9.5l6.1-.9z"/>',
 "child":'<circle cx="12" cy="5" r="2.5"/><path d="M12 8v7M8 11l4-2 4 2M9 21l3-6 3 6"/>',
 "bolt":'<path d="M13 2L4 14h7l-1 8 9-12h-7z"/>',
 "sun":'<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/>',
 "grid":'<rect x="3" y="3" width="7" height="7" rx="2"/><rect x="14" y="3" width="7" height="7" rx="2"/><rect x="3" y="14" width="7" height="7" rx="2"/><rect x="14" y="14" width="7" height="7" rx="2"/>',
 "abc":'<path d="M4 18l4-12 4 12M5.5 14h5M14 6h3.5a3 3 0 0 1 0 6H14zM14 12h4a3 3 0 0 1 0 6h-4z"/>',
 "heart":'<path d="M20.8 4.6a5.5 5.5 0 0 0-7.8 0L12 5.7l-1-1.1a5.5 5.5 0 0 0-7.8 7.8L12 21.2l8.8-8.8a5.5 5.5 0 0 0 0-7.8z"/>',
 "euro":'<path d="M18 7a7 7 0 1 0 0 10M4 10h10M4 14h10"/>',
 "check":'<path d="M5 12.5l4.5 4.5L19 7.5"/>',
 "edit":'<path d="M12 20h9M16.5 3.5a2.1 2.1 0 0 1 3 3L7 19l-4 1 1-4z"/>',
 "mask":'<path d="M3 9a3 3 0 0 1 3-3h12a3 3 0 0 1 3 3v3a4 4 0 0 1-4 4h-1.5L14 13h-4l-1.5 3H7a4 4 0 0 1-4-4z"/>',
}
def ic(name, cls=""):
    c = f' class="{cls}"' if cls else ""
    return f'<svg{c} viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{I[name]}</svg>'
WA_SVG = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M17.5 14.4c-.3-.1-1.8-.9-2-1-.3-.1-.5-.1-.7.1-.2.3-.8 1-.9 1.2-.2.2-.3.2-.6.1-.3-.1-1.3-.5-2.4-1.5-.9-.8-1.5-1.8-1.7-2.1-.2-.3 0-.5.1-.6l.4-.5c.2-.2.2-.3.3-.5.1-.2 0-.4 0-.5l-.9-2.2c-.2-.6-.5-.5-.7-.5h-.6c-.2 0-.5.1-.8.4-.3.3-1 1-1 2.5s1.1 2.9 1.2 3.1c.1.2 2.1 3.2 5.1 4.5.7.3 1.3.5 1.7.6.7.2 1.4.2 1.9.1.6-.1 1.8-.7 2-1.4.2-.7.2-1.3.2-1.4-.1-.2-.3-.3-.6-.4zM12 21.8a9.8 9.8 0 0 1-5-1.4l-.4-.2-3.7 1 1-3.6-.2-.4A9.8 9.8 0 1 1 12 21.8zm0-21.6A11.8 11.8 0 0 0 1.9 17.9L.2 24l6.3-1.6A11.8 11.8 0 1 0 12 .2z"/></svg>'
FB_SVG = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M14 8V6c0-.9.6-1 1-1h2.5V1H14c-3.4 0-4 2.5-4 4.2V8H7v4h3v11h4V12h3l.5-4z"/></svg>'
IG_SVG = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="1" fill="currentColor"/></svg>'
G_SVG = '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="#4285F4" d="M23.5 12.3c0-.8-.1-1.6-.2-2.3H12v4.5h6.5a5.6 5.6 0 0 1-2.4 3.6v3h3.9c2.2-2.1 3.5-5.1 3.5-8.8z"/><path fill="#34A853" d="M12 24c3.2 0 6-1.1 7.9-2.9l-3.9-3c-1.1.7-2.4 1.2-4 1.2-3.1 0-5.7-2.1-6.6-4.9h-4v3.1A12 12 0 0 0 12 24z"/><path fill="#FBBC05" d="M5.4 14.3a7.2 7.2 0 0 1 0-4.6V6.6h-4a12 12 0 0 0 0 10.8z"/><path fill="#EA4335" d="M12 4.8c1.7 0 3.3.6 4.6 1.8l3.4-3.4A12 12 0 0 0 1.4 6.6l4 3.1C6.3 6.9 8.9 4.8 12 4.8z"/></svg>'

# ---------------------------------------------------------------- waves (logo motif)
def _wave(period, amp, y, width=2880):
    d = f"M0 {y} Q{period/4} {y-amp} {period/2} {y}"
    x = period / 2
    while x < width:
        x += period / 2
        d += f" T{x:g} {y}"
    return d
def waves(fill="#fff"):
    w1 = _wave(360, 26, 64) + " L2880 120 L0 120 Z"
    w2 = _wave(480, 18, 50)
    w3 = _wave(360, 14, 38)
    return f'''<div class="waves" aria-hidden="true">
<svg class="w2" viewBox="0 0 2880 120" preserveAspectRatio="none"><path d="{w2}" fill="none" stroke="#0A8BC4" stroke-width="5" opacity=".9"/></svg>
<svg class="w3" viewBox="0 0 2880 120" preserveAspectRatio="none"><path d="{w3}" fill="none" stroke="#E0385A" stroke-width="4"/></svg>
<svg viewBox="0 0 2880 120" preserveAspectRatio="none"><path d="{w1}" fill="{fill}"/></svg></div>'''

# ---------------------------------------------------------------- navigation
NAV = [
 ("home","Home",None),
 ("doelgroepen","Doelgroepen",[("doelgroepen","Alle doelgroepen","Leren zwemmen met vertrouwen","grid"),("zwem-abc","Zwem-ABC","Diploma A, B en C","abc"),("peuterzwemmen","Peuterzwemmen","Vanaf 3,5 jaar","child"),("specifieke-doelgroepen","Specifieke doelgroepen","Zwemvaardigheid, snorkelen, speciaal onderwijs","mask")]),
 ("pakketten","Zwemlespakketten",[("regulier","Regulier","45 minuten, op eigen tempo","wave"),("turbo-zwemmen","Turbo zwemmen","Versneld met diplomagarantie","bolt"),("vakantie-zwemmen","Vakantie zwemmen","Intensief in de schoolvakanties","sun")]),
 ("tarieven","Tarieven",[("tarieven","Tarieven","Alle pakketten en prijzen","euro"),("betaalmomenten","Betaalmomenten","Lesgeld per blok","cal")]),
 ("rooster","Rooster",None),
 ("contact","Contact",None),
]
def group_of(slug):
    for key,_,sub in NAV:
        if key == slug: return key
        if sub and any(s[0]==slug for s in sub): return key
    return None

def header(cur):
    g = group_of(cur)
    items = []
    for key,label,sub in NAV:
        if not sub:
            ac = ' aria-current="page"' if key==cur else ""
            items.append(f'<li><a class="nl" href="{L(key)}"{ac}>{label}</a></li>')
        else:
            subs = "".join(f'<li><a href="{L(s)}"{" aria-current=\"page\"" if s==cur else ""}><span class="dot">{ic(icn)}</span><span>{t}<small>{d}</small></span></a></li>' for s,t,d,icn in sub)
            cl = "has cur" if g==key else "has"
            items.append(f'<li class="{cl}"><button class="nl" type="button" aria-expanded="false" aria-haspopup="true">{label}{ic("down")}</button><ul class="sub">{subs}</ul></li>')
    drawer = []
    for key,label,sub in NAV:
        if not sub:
            drawer.append(f'<a class="dl" href="{L(key)}"{" aria-current=\"page\"" if key==cur else ""}>{label}{ic("arr")}</a>')
        else:
            drawer.append(f'<h4>{label}</h4>' + "".join(f'<a class="dl" href="{L(s)}"{" aria-current=\"page\"" if s==cur else ""}>{t}{ic("arr")}</a>' for s,t,_,_ in sub))
    return f'''<a class="skip" href="#main">Naar de inhoud</a>
<div class="util"><div class="wrap">
<a href="tel:{PHONE}">{ic("phone")}{PHONE_H}</a>
<a href="mailto:{MAIL}" class="hide-xs">{ic("mail")}{MAIL}</a>
<span class="push hide-s" style="display:inline-flex;gap:7px;align-items:center">{ic("pin")}{ADDR}</span>
<a href="{L("aanmelden-proefles")}" class="hide-xs">{ic("star")}Proefles aanvragen</a>
</div></div>
<header class="hdr"><div class="wrap">
<a class="brand" href="{L("home")}" aria-label="Zwemschool The Talents, naar de homepage"><img src="{A("img/logo-the-talents.png")}" alt="Zwemschool The Talents logo" width="404" height="184"></a>
<nav class="nav" aria-label="Hoofdmenu"><ul>{"".join(items)}</ul>
<a class="btn sm" href="{L("inschrijven")}" style="margin-left:10px">Inschrijven{ic("arr","arr")}</a></nav>
<button class="burger" type="button" aria-label="Menu openen" aria-controls="drawer" aria-expanded="false">{ic("menu")}</button>
</div></header>
<div class="drawer" id="drawer" role="dialog" aria-modal="true" aria-label="Menu" inert>
<div class="top"><img src="{A("img/logo-the-talents.png")}" alt="The Talents" width="404" height="184"><button class="x" type="button" aria-label="Menu sluiten">{ic("x")}</button></div>
{"".join(drawer)}
<a class="btn" href="{L("inschrijven")}">Inschrijven{ic("arr","arr")}</a>
<a class="btn ghost light" style="margin-top:10px;width:100%" href="{L("aanmelden-proefles")}">Proefles aanvragen</a>
<div class="contact"><a href="tel:{PHONE}">{PHONE_H}</a><a href="mailto:{MAIL}">{MAIL}</a><span style="color:#AFC0F5">{ADDR}</span></div>
</div>'''

def footer():
    return f'''<footer class="foot">{waves("#fff")}<div class="wrap">
<div class="fgrid4">
<div><a class="logo" href="{L("home")}"><img src="{A("img/logo-the-talents.png")}" alt="Zwemschool The Talents" width="404" height="184" loading="lazy"></a>
<p>Zwemlessen in kleine groepjes, met gediplomeerde en ervaren docenten. Wij kiezen voor kwaliteit! Jij ook?</p>
<div class="socials"><a href="{FB}" aria-label="The Talents op Facebook">{FB_SVG}</a><a href="{IG}" aria-label="The Talents op Instagram">{IG_SVG}</a><a href="{WA}" aria-label="WhatsApp The Talents">{WA_SVG}</a></div></div>
<div><h4>Zwemles</h4><ul>
<li><a href="{L("zwem-abc")}">Zwem-ABC</a></li><li><a href="{L("peuterzwemmen")}">Peuterzwemmen</a></li><li><a href="{L("specifieke-doelgroepen")}">Specifieke doelgroepen</a></li><li><a href="{L("regulier")}">Regulier</a></li><li><a href="{L("turbo-zwemmen")}">Turbo zwemmen</a></li><li><a href="{L("vakantie-zwemmen")}">Vakantie zwemmen</a></li></ul></div>
<div><h4>Informatie</h4><ul>
<li><a href="{L("tarieven")}">Tarieven</a></li><li><a href="{L("betaalmomenten")}">Betaalmomenten</a></li><li><a href="{L("rooster")}">Rooster</a></li><li><a href="{L("inschrijven")}">Inschrijven</a></li><li><a href="{L("aanmelden-proefles")}">Proefles aanvragen</a></li><li><a href="{L("contact")}">Contact</a></li></ul></div>
<div><h4>Contact</h4><ul class="ct">
<li>{ic("pin")}<span>Zwemschool The Talents<br>{ADDR}</span></li>
<li>{ic("phone")}<a href="tel:{PHONE}">{PHONE_H}</a></li>
<li>{ic("mail")}<a href="mailto:{MAIL}">{MAIL}</a></li></ul></div>
</div>
<div class="legalbar"><span>© <span data-year>2026</span> Zwemschool The Talents. Alle rechten voorbehouden.</span>
<a href="{L("algemene-voorwaarden")}">Algemene voorwaarden</a><a href="{L("privacyverklaring-zwemschool-the-talents")}">Privacyverklaring</a>
<a class="push" href="https://webtik.nl/">Websiteontwerp door WebTik</a></div>
</div></footer>
<a class="wa" href="{WA}" aria-label="Stuur ons een WhatsApp-bericht">{WA_SVG}</a>'''

def phero(title, lead, crumbs, kicker=""):
    cr = f'<li><a href="{L("home")}">Home</a></li>' + "".join(f'<li><a href="{L(s)}">{t}</a></li>' if s else f'<li aria-current="page">{t}</li>' for s,t in crumbs)
    k = f'<p class="kicker">{kicker}</p>' if kicker else ""
    return f'''<section class="phero">{waves("#fff")}<div class="wrap">
<div><ol class="crumbs" aria-label="Kruimelpad">{cr}</ol>{k}<h1>{title}</h1><p class="lead">{lead}</p></div>
<div class="swimmer" aria-hidden="true"><img src="{A("img/logo-zwemmer.png")}" alt="" width="600" height="280"></div>
</div></section>'''

def cta(title="Wij kiezen voor kwaliteit! Jij ook?", text="Uw kind kan vrijwel direct starten. Schrijf in via het online inschrijfformulier, of meld u vrijblijvend aan voor een proefles.", b1=("inschrijven","Inschrijven"), b2=("aanmelden-proefles","Proefles aanvragen")):
    return f'''<section class="band"><div class="wrap"><div class="cta rv">
<div><h2>{title}</h2><p>{text}</p><div class="btns"><a class="btn" href="{L(b1[0])}">{b1[1]}{ic("arr","arr")}</a><a class="btn ghost light" href="{L(b2[0])}">{b2[1]}</a></div></div>
<div class="art" aria-hidden="true"><svg viewBox="0 0 120 120"><circle cx="60" cy="60" r="56" fill="none" stroke="rgba(255,255,255,.55)" stroke-width="2" stroke-dasharray="3 6"/><circle cx="60" cy="60" r="38" fill="none" stroke="#fff" stroke-width="24"/><circle cx="60" cy="60" r="38" fill="none" stroke="#0E1660" stroke-width="24" stroke-dasharray="20.85 38.84" stroke-dashoffset="10.4"/><circle cx="60" cy="60" r="26" fill="none" stroke="rgba(0,0,0,.12)" stroke-width="1.5"/></svg></div>
</div></div></section>'''

def price(p):
    alt = "".join(f"<li>{x}</li>" for x in p.get("alt", []))
    alt = f'<ul class="alt">{alt}</ul>' if alt else ""
    ticks = "".join(f"<li>{x}</li>" for x in p["ticks"])
    flag = f'<span class="flag">{p["flag"]}</span>' if p.get("flag") else ""
    dl = f'<a class="dl" href="{A("downloads/Voorwaarden-deelname-ABC-pakketten.docx")}" download>{ic("dl")}Download hier de voorwaarden</a>' if p.get("dl") else ""
    cls = "price hl" if p.get("hl") else "price"
    col = f' style="--c:{p["c"]}"' if p.get("c") else ""
    return f'''<article class="{cls} rv"{col}>{flag}<h3>{p["t"]}</h3><p class="desc">{p["d"]}</p>
<div class="amt">{p["amt"]}<small>{p["per"]}</small></div>{alt}<ul class="ticks">{ticks}</ul>{dl}
<a class="btn{' aqua' if not p.get('hl') else ''}" href="{L("inschrijven")}">Inschrijven{ic("arr","arr")}</a></article>'''

EXCL = "Excl. €30 inschrijfkosten"
BLOK = "U betaalt per blok dat kan bestaan uit 10, 11 of 12 lessen."
P = {
 "abc": dict(t="Zwemles ABC regulier", flag="Meest voordelig", hl=True, d=f"Meest voordelige pakket, inclusief periodieke ontwikkelrapportage. {BLOK}", amt="€17", per="per les van 45 min", alt=["€22 per les van 60 min","€34 per les van 90 min"], ticks=["Vanaf 5 jaar","10, 11 of 12 zwemlessen per zwemblok","Volg de ontwikkeling online",EXCL]),
 "strip": dict(t="Zwemles strippenkaart", d="Flexibel zelf kiezen wanneer uw kind meedoet met zwemles (€18,50 per les).", amt="€200", per="per 10 lessen", ticks=["Ideaal voor drukke ouders","Een halfjaar geldig","Niet overdraagbaar",EXCL], c="var(--blue)"),
 "turbo": dict(t="Turbo pakketten ABC", d="1x per week, 90 minuten per les.", amt="€1050", per="A-diploma", alt=["Pakket B-diploma: €450","Pakket C-diploma: €350"], ticks=["Vanaf 5 jaar oud","Lesduur 90 min per les"], dl=True, c="var(--rasp)"),
 "peuter": dict(t="Peuterzwemmen", d=f"Inclusief periodieke ontwikkelrapportage. {BLOK}", amt="€14", per="per les van 30 min", alt=["€28 per les van 60 min"], ticks=["Leeftijd vanaf 3,5 jaar","10 zwemlessen per zwemblok","Betalen per blok","Lesduur 30 min","Kleine groepen",EXCL], c="var(--aqua)"),
 "zv": dict(t="Zwemvaardigheid 1, 2 en 3", d=BLOK, amt="€23", per="per les van 60 min", ticks=["Periodieke rapportage online","ABC-diploma is vereist","Lesduur 60 min",EXCL], c="var(--navy)"),
 "snorkel": dict(t="Snorkelen 1, 2 en 3", d=BLOK, amt="€23", per="per les van 60 min", ticks=["Periodieke rapportage online","ABC-diploma is vereist","Lesduur 60 min",EXCL], c="var(--aqua)"),
}

# ---------------------------------------------------------------- page shell
def page(slug, title, desc, body, extra_ld=None, robots="index,follow"):
    canon = DOMAIN + ("/" if slug == "home" else f"/{slug}/")
    full = title if slug == "home" else f"{title} | Zwemschool The Talents"
    org = {"@context":"https://schema.org","@type":"SportsActivityLocation","name":"Zwemschool The Talents","url":DOMAIN+"/","logo":DOMAIN+"/img/logo-the-talents.png","image":DOMAIN+"/img/team-the-talents.webp","telephone":PHONE,"email":MAIL,
           "address":{"@type":"PostalAddress","streetAddress":"Snelliuslaan 1","postalCode":"1171 CZ","addressLocality":"Badhoevedorp","addressCountry":"NL"},"sameAs":[FB,IG],"areaServed":["Badhoevedorp","Amsterdam"]}
    lds = [org] + (extra_ld or [])
    ld = "".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in lds)
    search = "Website van Zwemschool The Talents: zwemlessen in kleine groepjes voor kinderen, met Zwem-ABC, peuterzwemmen, turbo- en vakantiezwemmen. Bezoekers bekijken tarieven, rooster en betaalmomenten, schrijven hun kind in of vragen een proefles aan. Diepblauw zwembaddesign met golven, lijnen van zwembanen en echte foto's. Ook bekend als zwemschool-website of zwemles-site."
    return f'''<!DOCTYPE html>
<html lang="nl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(full)}</title>
<meta name="claude:search" content="{e(search)}">
<meta name="description" content="{e(desc)}">
<meta name="robots" content="{robots}">
<link rel="canonical" href="{canon}">
<meta name="theme-color" content="#0E1660">
<meta property="og:type" content="website"><meta property="og:locale" content="nl_NL"><meta property="og:site_name" content="Zwemschool The Talents">
<meta property="og:title" content="{e(full)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{canon}"><meta property="og:image" content="{DOMAIN}/img/instructeur-met-leerling.webp">
<link rel="icon" href="{A("img/favicon.png")}" type="image/png"><link rel="apple-touch-icon" href="{A("img/favicon.png")}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Baloo+2:wght@600;700;800&family=Nunito:wght@400;600;700;800&display=swap">
<link rel="stylesheet" href="{A("assets/style.css")}">
<script>document.documentElement.classList.add('js')</script>
{ld}
</head>
<body>
{header(slug)}
<main id="main">
{body}
</main>
{footer()}
<script src="{A("assets/site.js")}" defer></script>
</body>
</html>'''

# ---------------------------------------------------------------- pages
PAGES = {}
def reg(slug, title, desc, **kw):
    def deco(fn): PAGES[slug] = (title, desc, fn, kw); return fn
    return deco

REVS = [
 ("Rahiel","#0A8BC4","Zwemschool The Talents is een echte aanrader. Binnen 1 jaar heeft mijn zoon zijn A, B en C diploma behaald. Ze zwemmen in kleine groepen zodat je kind voldoende aandacht krijgt en er wordt duidelijk gecommuniceerd richting de ouders en ze staan altijd klaar voor vragen. Kortom, een zeer tevreden ouder die het een ieder aanraad om zijn/haar kind hier onder te brengen."),
 ("J Elmo","#D72E52","Een zeer goeie zwemschool. De zwemlessen zijn uitstekend, net als de zwemleraren die onze zoontje onder hun hoede hadden. Kleine groepjes en maatwerk. Mijn zoontje heeft zijn A, B en C diploma behaald. Ik raad iedereen aan om hier zijn kinderen aan te melden."),
 ("Havva Tuncer","#004A8C","Een hele fijne en kindvriendelijke zwemschool met een betrokken, geduldig en deskundig zwemteam waarbij leren zwemmen ook spelenderwijs gebeurd. De juffen en de meesters zijn lief voor de kinderen. Onze dochter heeft haar A, B en C diploma gehaald. Op de dag van haar afzwemmen voor haar C zei onze dochter ‘Ik ga meester Ouahib missen’. We kijken terug op een mooie reis in het water met veel waterpret voor onze dochter. We hebben haar echt zien groeien tijdens haar reis in het water."),
 ("Mitchell Alvares","#0E1660","Geweldige zwemschool! Goede en persoonlijke begeleiding van de kinderen. De kinderen zwommen eerst bij optisport in het sloterparkbad. Bij het sloterparkbad zagen we na maanden zwemlessen nauwelijks progressie. Na onderzoek terecht gekomen bij The Talents! Bij The talents wordt er les gegeven in kleine groepen en er is veel persoonlijke begeleiding. Mijn zoon had zijn A,B en C binnen no time. The talents is echt een aanrader voor alle ouders in Amsterdam en omgeving."),
 ("Ellae Atmani","#0A8BC4","Afgelopen week heeft mijn zoontje zijn A-diploma behaald. Wij zijn super tevreden over de manier van lesgeven. Het zijn kleine groepjes en de leraren geven de kinderen persoonlijk aandacht. Eindelijk een zwemschool die kinderen niet als nummertje ziet, maar echt om ze geeft. Op naar het volgende diploma van mn jongste zoontje."),
]
FAQ = [
 ("Hoe kan ik mijn kind inschrijven?", f'U kunt uw kind inschrijven via het <a href="{{ins}}">online inschrijfformulier</a> op onze website.'),
 ("Wat zijn de kosten van de zwemlessen?", f'De tarieven voor onze zwemlessen vindt u op de pagina <a href="{{tar}}">Tarieven</a> op onze website.'),
 ("Hoe groot zijn de lesgroepen?", "Wij werken met kleine groepen om persoonlijke aandacht te garanderen."),
 ("Wat is het niveau van de instructeurs?", "Onze instructeurs zijn gediplomeerd en zeer ervaren."),
 ("Hoe lang duurt het om een diploma te behalen?", "Dit varieert per kind, afhankelijk van het leertempo. We bieden maatwerk om elk kind optimaal te ondersteunen."),
 ("Zijn er wachtlijsten?", "Wij hebben beperkte wachtlijsten, waardoor uw kind vrijwel direct kan starten."),
]
STEPS = [
 ("Inschrijving","Ouders schrijven hun kind in via het online inschrijfformulier op de website."),
 ("Intake en niveaubepaling","We starten met een intakegesprek en een eerste zwemles om het niveau van het kind te bepalen."),
 ("Lesrooster en groepsindeling","Op basis van het niveau wordt het kind ingedeeld in een geschikte lesgroep. We werken met kleine groepen voor optimale begeleiding."),
 ("Start zwemlessen","De zwemlessen beginnen volgens het afgesproken rooster. Elke les duurt ongeveer 45 minuten."),
 ("Voortgangscontrole","De voortgang van elk kind wordt regelmatig geëvalueerd. Bij voldoende vooruitgang kunnen ze doorstromen naar een hoger niveau."),
 ("Extra ondersteuning (indien nodig)","Als een kind extra hulp nodig heeft, bieden we maatwerklessen aan om aan specifieke behoeften te voldoen."),
 ("Diploma-uitreiking","Na het behalen van alle benodigde vaardigheden wordt het zwemdiploma uitgereikt tijdens een feestelijke ceremonie."),
]
def faq_html():
    out = []
    for i,(q,a) in enumerate(FAQ):
        a = a.replace("{ins}", L("inschrijven")).replace("{tar}", L("tarieven"))
        out.append(f'<details class="rv"{" open" if i==0 else ""}><summary>{q}<i aria-hidden="true"></i></summary><div class="a"><p>{a}</p></div></details>')
    return '<div class="faq">' + "".join(out) + "</div>"
def reviews_html():
    cards = "".join(f'''<article class="rev"><p>{e(t)}</p><div class="who"><i class="av" style="background:{c}" aria-hidden="true">{n[0]}</i><div><b>{e(n)}</b><span>{G_SVG}Google review</span></div></div></article>''' for n,c,t in REVS)
    return f'''<div data-carousel><div class="revs" tabindex="0" role="region" aria-label="Reviews van ouders, gebruik de pijltjestoetsen om te scrollen">{cards}</div>
<div class="revnav"><a class="tlink" href="{REVIEWS}">Lees alle reviews op Google{ic("ext")}</a><div class="arrows"><button class="rbtn" type="button" data-prev aria-label="Vorige review">{ic("left")}</button><button class="rbtn" type="button" data-next aria-label="Volgende review">{ic("arr")}</button></div></div></div>'''

# ----- HOME
@reg("home", "Zwemschool The Talents | Zwemles in kleine groepjes, Badhoevedorp & Amsterdam",
     "Zwemschool The Talents: zwemles in kleine groepjes met gediplomeerde, ervaren docenten. Zwem-ABC, peuterzwemmen en turbozwemmen. Beperkte wachtlijsten, uw kind kan vrijwel direct starten.")
def p_home():
    lanes = [
     ("Maatwerk","Elk kind leert op zijn eigen tempo en niveau.","maatwerk"),
     ("Kleine groepen","Meer individuele aandacht en een persoonlijke benadering.","kleine-groep"),
     ("Zeer ervaren docenten","Gediplomeerde instructeurs met jarenlange ervaring.",None),
     ("Gratis parkeren","Bij ons zwembad in Badhoevedorp parkeert u gratis.",None),
     ("Leerlingvolgsysteem","Volg de ontwikkeling van uw kind online.",None),
    ]
    lane_html = "".join(f'''<div class="lane"><span class="no">{i}</span><div><h3>{t}</h3><p>{d}</p></div>{f'<a class="go" href="#{a}">Lees meer{ic("arr")}</a>' if a else ""}</div>''' for i,(t,d,a) in enumerate(lanes,1))
    steps = "".join(f'<li class="rv"><div><h3>Stap {i}: {t}</h3><p>{d}</p></div></li>' for i,(t,d) in enumerate(STEPS,1))
    return f'''
<section class="hero">{waves("#fff")}<div class="wrap">
<div>
<p class="tagline"><b>Zwemschool</b>Wij kiezen voor kwaliteit! Jij ook?</p>
<h1>Zwemlessen in <em>kleine groepjes</em></h1>
<p class="lead">Zwemschool The Talents is een zwemschool met jarenlange ervaring, voortgekomen uit onze passie voor zwemles geven. Met plezier en zelfvertrouwen leren zwemmen, met zeer ervaren en gediplomeerde docenten.</p>
<div class="btns"><a class="btn" href="{L("inschrijven")}">Aanmelden{ic("arr","arr")}</a><a class="btn ghost light" href="{L("aanmelden-proefles")}">Proefles aanvragen</a></div>
<div class="facts"><div><b>45 min</b><span>per zwemles</span></div><div><b>A·B·C</b><span>ENVOZ-diploma's</span></div><div><b>3</b><span>lesdagen per week</span></div></div>
</div>
<div class="stage">
<div class="ph p1"><img src="{A("img/instructeur-met-leerling.webp")}" alt="Instructeur van The Talents helpt een leerling bij de rand van het zwembad" width="768" height="768" fetchpriority="high"></div>
<div class="ph p2"><img src="{A("img/kinderen-zwemles-groep.webp")}" alt="Blije kinderen tijdens zwemles in een kleine groep" width="800" height="800"></div>
<img class="ball" src="{A("img/strandbal.png")}" alt="" width="69" height="69">
<div class="badge"><span class="mi fluit" aria-hidden="true"></span><div><b>Beperkte wachtlijsten</b><span>Uw kind kan vrijwel direct starten.</span></div></div>
</div>
</div></section>

<section class="band tight" style="padding-top:0"><div class="wrap">
<h2 class="sr">Waarom kiezen voor The Talents?</h2>
<div class="grid g3 usp">
<article class="card rv"><span class="mi fluit" aria-hidden="true"></span><h3>Beperkte wachtlijsten</h3><p>Uw kind kan vrijwel direct starten.</p></article>
<article class="card rv d1"><span class="mi flippers" aria-hidden="true"></span><h3>Kwaliteit voor dezelfde prijs</h3><p>Zwemmen in kleine groepjes voor hetzelfde tarief.</p></article>
<article class="card rv d2"><span class="mi badmeester" aria-hidden="true"></span><h3>Gediplomeerd &amp; ervaren</h3><p>Zeer ervaren en gediplomeerde docenten.</p></article>
</div>
</div></section>

<section class="band" style="padding-top:clamp(24px,3vw,40px)"><div class="wrap split">
<div class="media rv">
<div class="frame" style="aspect-ratio:4/4.3"><img src="{A("img/team-the-talents.webp")}" alt="Het team van Zwemschool The Talents bij het zwembad" width="1200" height="1248" loading="lazy"></div>
<div class="tag">Passie voor zwemles<small>Team The Talents</small></div>
</div>
<div class="rv d1">
<p class="kicker">Over ons</p>
<h2>Zwemschool The Talents</h2>
<p>Zwemschool The Talents is een zwemschool met jarenlange ervaring en is voortgekomen uit onze passie voor zwemles geven. Deze toewijding is duidelijk zichtbaar in ons team en onze lesmethoden.</p>
<p>Naast onze passie voor zwemles geven, hechten wij ook veel waarde aan de pedagogische kant van het zwemonderwijs. Onze instructeurs zijn getraind om niet alleen zwemvaardigheden aan te leren, maar ook om een veilige, ondersteunende en stimulerende omgeving te creëren waarin kinderen zich op hun gemak voelen en optimaal kunnen leren. We geloven dat het opbouwen van zelfvertrouwen en het bevorderen van positieve leerervaringen essentieel zijn voor het succes van onze leerlingen.</p>
<div class="btns"><a class="btn" href="{L("inschrijven")}">Inschrijven{ic("arr","arr")}</a><a class="btn ghost" href="{L("doelgroepen")}">Bekijk de doelgroepen</a></div>
</div>
</div></section>

<div class="rope aqua" aria-hidden="true"></div>
<section class="band pool"><div class="wrap">
<div class="sh rv"><p class="kicker">Vijf banen voorsprong</p><h2>Wat maakt ons uniek?</h2><p class="lead">Kwaliteit zit in de details: van de groepsgrootte tot het moment dat u gratis parkeert.</p></div>
<div class="lanes rv">{lane_html}</div>
<div class="btns" style="justify-content:center"><a class="btn" href="{L("tarieven")}">Tarieven{ic("arr","arr")}</a><a class="btn ghost" href="{L("aanmelden-proefles")}">Aanmelden proefles</a></div>
</div></section>

<section class="band" id="maatwerk"><div class="wrap split">
<div class="rv">
<p class="kicker">Maatwerk</p>
<h2>Zwemlessen met maatwerk</h2>
<p>Maatwerk is een essentieel aspect van ons zwemonderwijs bij Zwemschool The Talents. Wij zien elk kind als individu en erkennen dat elk kind zijn eigen leerproces doorloopt. Daarom organiseren wij elke week proef- en afzwemmomenten tijdens de lessen.</p>
<p>We begrijpen dat elk kind uniek is en zijn eigen leerbehoeften en -tempo heeft. Daarom passen we onze lesmethoden en instructie aan op basis van de individuele behoeften van elke leerling.</p>
<p>Onze ervaren instructeurs zijn bedreven in het observeren van de vaardigheden en het gedrag van elk kind en passen hun aanpak dienovereenkomstig aan. Of een kind nu snel leert en zich snel ontwikkelt, of extra tijd en aandacht nodig heeft om bepaalde vaardigheden onder de knie te krijgen, we streven ernaar om een lesomgeving te creëren die aansluit bij de unieke behoeften van elke leerling.</p>
<p>Door maatwerk kunnen we ervoor zorgen dat elk kind zich op zijn gemak voelt en het vertrouwen krijgt om te leren zwemmen op zijn eigen tempo en niveau. Dit stelt ons in staat om een effectieve en plezierige leerervaring te bieden, waarbij de focus ligt op het individuele leerproces en de vooruitgang van elke leerling.</p>
<div class="btns"><a class="btn" href="{L("inschrijven")}">Direct starten{ic("arr","arr")}</a><a class="btn ghost" href="{L("tarieven")}">Tarieven</a></div>
</div>
<div class="media rv d1">
<div class="frame" style="aspect-ratio:1"><img src="{A("img/instructeur-met-leerling.webp")}" alt="Persoonlijke begeleiding: instructeur en leerling bij de zwembadrand" width="768" height="768" loading="lazy"></div>
<div class="tag">Elke week<small>proef- en afzwemmomenten</small></div>
</div>
</div></section>

<section class="band pool" id="kleine-groep"><div class="wrap split flip">
<div class="rv d1">
<p class="kicker">Kleine groepen</p>
<h2>Zwemles in een kleine groep</h2>
<p>Bij Zwemschool The Talents streven we ernaar om een optimale leeromgeving te bieden door te werken met kleine groepen. Door bewust te kiezen voor kleinere groepen kunnen we meer individuele aandacht geven aan elke leerling en een persoonlijkere benadering hanteren. Dit zorgt ervoor dat onze instructeurs beter kunnen inspelen op de behoeften en leerstijlen van elk kind.</p>
<p>Kleine groepen stellen ons ook in staat om een veilige en ondersteunende omgeving te creëren waarin kinderen zich op hun gemak voelen om te leren en te experimenteren. Leerlingen kunnen meer interactie hebben met de instructeur en elkaar, waardoor ze elkaar kunnen aanmoedigen en van elkaar kunnen leren.</p>
<p>Bovendien maakt het werken met kleine groepen het mogelijk om de voortgang van elke leerling nauwlettend te volgen en individuele uitdagingen aan te gaan. Dit draagt bij aan een effectiever leerproces en een hogere mate van betrokkenheid bij de zwemlessen.</p>
<div class="btns"><a class="btn" href="{L("inschrijven")}">Inschrijven{ic("arr","arr")}</a></div>
</div>
<div class="media rv">
<div class="frame" style="aspect-ratio:1"><img src="{A("img/kinderen-zwemles-groep.webp")}" alt="Zwemles in een kleine groep met badmutsen en veel plezier" width="800" height="800" loading="lazy"></div>
<div class="mini" aria-hidden="true"><img src="{A("img/zwembad-banen.webp")}" alt="" width="354" height="234" loading="lazy"></div>
</div>
</div></section>

<section class="band"><div class="wrap">
<div class="sh c rv"><p class="kicker">Van eerste plons tot diploma</p><h2>Het Zwem-ABC en verder</h2><p class="lead">Wij begeleiden kinderen naar hun zwemdiploma A, B of C, met ENVOZ-diploma's die wereldwijd erkend zijn. Daarna kan uw kind verder met zwemvaardigheid of snorkelen.</p></div>
<div class="route">
<div class="step rv"><div class="disc">A</div><div><h3>Diploma A</h3><p>Drijven, onder water gaan, oriënteren en de basis van schoolslag en rugslag.</p></div></div>
<div class="step rv d1"><div class="disc">B</div><div><h3>Diploma B</h3><p>Meer uithoudingsvermogen, veilig zwemmen met kleding aan en betere techniek.</p></div></div>
<div class="step rv d2"><div class="disc">C</div><div><h3>Diploma C</h3><p>Veilig zwemmen in situaties die vergelijkbaar zijn met open water.</p></div></div>
<div class="step rv d3"><div class="disc">1·2·3</div><div><h3>Zwemvaardigheid</h3><p>Uitdagend, sportief en afwisselend: voor kinderen die verder willen.</p></div></div>
</div>
<div class="btns" style="justify-content:center"><a class="btn aqua" href="{L("zwem-abc")}">Meer over het Zwem-ABC{ic("arr","arr")}</a></div>
</div></section>

<section class="band pool"><div class="wrap">
<div class="sh rv"><p class="kicker">Reviews</p><h2>Wat ouders over ons vertellen</h2></div>
{reviews_html()}
</div></section>

<section class="band deep" style="position:relative;overflow:hidden"><div class="wrap split" style="align-items:start">
<div class="rv" style="position:sticky;top:130px">
<p class="kicker">Zo werken wij</p>
<h2>Onze werkwijze</h2>
<p class="lead">Wij bieden persoonlijke zwemlessen aan voor kinderen van alle leeftijden en niveaus. Ons doel is om elk kind met plezier en zelfvertrouwen te leren zwemmen.</p>
<div class="frame mt" style="aspect-ratio:4/3"><img src="{A("img/diploma-en-shirt-800.webp")}" alt="Shirt van The Talents met zwemdiploma's" width="800" height="600" loading="lazy"></div>
<div class="btns"><a class="btn" href="{L("inschrijven")}">Aanmelden voor zwemles{ic("arr","arr")}</a></div>
</div>
<ol class="track">{steps}</ol>
</div></section>

<section class="band"><div class="wrap split" style="align-items:start">
<div class="rv">
<p class="kicker">FAQ</p>
<h2>Veelgestelde vragen</h2>
<p class="lead">Staat uw vraag er niet bij? Bel <a href="tel:{PHONE}">{PHONE_H}</a> of mail <a href="mailto:{MAIL}">{MAIL}</a>.</p>
<img class="faq-kid" src="{A("img/jongen-zwembroek.webp")}" alt="Lachende jongen in zwembroek met zwembril" width="333" height="506" loading="lazy">
</div>
{faq_html()}
</div></section>

{cta("Op zoek naar de beste zwemschool?", "Bent u nog niet overtuigd en wilt u eerst een keer komen kijken? U bent van harte welkom. Neem contact met ons op voor meer informatie.", ("contact","Contact opnemen"), ("aanmelden-proefles","Proefles aanvragen"))}
'''

def faq_ld():
    return [{"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":H.unescape(a.replace("{ins}","").replace("{tar}","")).replace('<a href="">',"").replace("</a>","")}} for q,a in FAQ]}]
PAGES["home"][3]["ld"] = faq_ld

# ----- INSCHRIJVEN (Wescore embed, as on the current site)
@reg("inschrijven", "Inschrijven", "Schrijf uw kind online in bij Zwemschool The Talents. Zwemles in kleine groepjes, beperkte wachtlijsten: uw kind kan vrijwel direct starten.")
def p_inschrijven():
    return f'''{phero("Inschrijven","Schrijf uw kind in via ons online inschrijfformulier. Na uw inschrijving plannen we in overleg de eerste zwemles.",[(None,"Inschrijven")],"Welkom bij The Talents")}
<section class="band" style="padding-top:clamp(20px,3vw,40px)"><div class="wrap split wide" style="align-items:start">
<div class="embed wescore rv" id="inschrijfformulier">
<script>(function (w, d, s, t, i) {{ var f = d.getElementsByTagName(s)[0], j = d.createElement(s); j.async = true; j.src = 'https://the-talents.we-score-api.nl/api/forms/js?token='+t+'&id='+i; f.parentNode.insertBefore(j, f); }})(window, document, 'script', 'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiIxNWM3OWQwYi04MmZmLTRkZjMtYWQ0YS01YmM3MTUxYjkzMzMiLCJleHAiOm51bGwsImp0aSI6IjE1Yzc5ZDBiLTgyZmYtNGRmMy1hZDRhLTViYzcxNTFiOTMzM29hYlk0YzZ6U0EifQ.qXJZwfglbfg40OBg3sLEb78g8P1hQCthaH1wSCgE7I0', 'we-score-form-297');</script>
<div id="we-score-form-297"><p class="loading"><i aria-hidden="true"></i>Het inschrijfformulier wordt geladen…</p></div>
<div class="fb"><div class="bub">{ic("edit")}</div><h3>Het inschrijfformulier van We-Score</h3><p>Hier laadt op de live website het beveiligde inschrijfformulier van ons leerlingvolgsysteem We-Score. In deze preview kan het niet worden geladen.</p><a class="btn" href="{L("aanmelden-proefles")}">Liever eerst een proefles?{ic("arr","arr")}</a></div>
</div>
<aside class="stack">
<div class="card rv d1"><h3>Zo werkt het</h3><ol class="track" style="margin-top:14px">
<li style="background:var(--pool);border-color:var(--line)"><div><h3 style="color:var(--navy)">Inschrijven</h3><p style="color:var(--ink-2)">Vul het formulier in met de gegevens van u en uw kind.</p></div></li>
<li style="background:var(--pool);border-color:var(--line)"><div><h3 style="color:var(--navy)">Kies uw pakket</h3><p style="color:var(--ink-2)">De strippenkaart met veel flexibiliteit of het voordelige abonnement.</p></div></li>
<li style="background:var(--pool);border-color:var(--line)"><div><h3 style="color:var(--navy)">Eerste zwemles</h3><p style="color:var(--ink-2)">De eerste zwemles wordt in samenspraak met u ingepland.</p></div></li></ol></div>
<div class="note rv d2">{ic("info")}<p>De inschrijfkosten bedragen €30. Kinderen kunnen worden ingeschreven vanaf 3,5 jaar. Bekijk ook de <a href="{L("tarieven")}">tarieven</a> en de <a href="{L("algemene-voorwaarden")}">algemene voorwaarden</a>.</p></div>
<div class="cinfo rv d3"><a class="ci" href="tel:{PHONE}"><span class="i">{ic("phone")}</span><span><b>Vragen? Bel ons</b><span>{PHONE_H}</span></span></a><a class="ci" href="mailto:{MAIL}"><span class="i">{ic("mail")}</span><span><b>Of mail ons</b><span>{MAIL}</span></span></a></div>
</aside>
</div></section>'''

# ----- TARIEVEN
@reg("tarieven", "Tarieven", "Tarieven zwemles bij Zwemschool The Talents: Zwemles ABC vanaf €17 per les, strippenkaart, turbo pakketten, peuterzwemmen, zwemvaardigheid en snorkelen.")
def p_tarieven():
    cards = "".join(price(P[k]) for k in ["abc","strip","turbo","peuter","zv","snorkel"])
    return f'''{phero("Tarieven voor zwemlessen","Kies het pakket dat bij uw kind past: van het voordelige ABC-abonnement tot de flexibele strippenkaart en de turbo pakketten.",[(None,"Tarieven")],"Heldere prijzen")}
<section class="band" style="padding-top:clamp(20px,3vw,40px)"><div class="wrap">
<div class="prices">{cards}</div>
<div class="note rv">{ic("info")}<p>Alle tarieven op de website zijn exclusief inschrijf- en afzwemkosten. Lesgeld betaalt u per blok; bekijk de <a href="{L("betaalmomenten")}">betaalmomenten</a>.</p></div>
</div></section>
<div class="rope aqua" aria-hidden="true"></div>
<section class="band pool"><div class="wrap">
<div class="sh c rv"><p class="kicker">The Talents</p><h2>Onze werkwijze</h2></div>
<div class="route r3">
<div class="step rv"><div class="disc">1</div><div><h3>Inschrijven</h3><p>U schrijft zich in via de website door op een van de knoppen ‘Inschrijven’ te klikken.</p></div></div>
<div class="step rv d1"><div class="disc">2</div><div><h3>Kies uw pakket</h3><p>Kies voor de strippenkaart met veel flexibiliteit of voor het voordelige abonnement.</p></div></div>
<div class="step rv d2"><div class="disc">3</div><div><h3>Eerste zwemles</h3><p>De eerste zwemles wordt in samenspraak met u ingepland.</p></div></div>
</div></div></section>
{cta()}'''

# ----- BETAALMOMENTEN
@reg("betaalmomenten", "Betaalmomenten", "Betaalmomenten bij Zwemschool The Talents: lesgeld betaalt u per blok, vóór de start van het nieuwe blok. Blok 1 augustus, blok 2 november, blok 3 januari, blok 4 april.")
def p_betaal():
    blks = [("1","Augustus"),("2","November"),("3","Januari"),("4","April")]
    b = "".join(f'<div class="blk rv d{i}"><span class="n"><span>Blok<b>{n}</b></span></span><h3>{m}</h3><p>Betaalmoment blok {n}</p></div>' for i,(n,m) in enumerate(blks))
    return f'''{phero("Betaalmomenten","Lesgeld betaling in blokken: elk kind betaalt het lesgeld voordat het nieuwe blok start.",[("tarieven","Tarieven"),(None,"Betaalmomenten")],"Lesgeld")}
<section class="band pool"><div class="wrap">
<div class="sh rv"><h2>Lesgeld betaling in blokken</h2><p class="lead">Elk kind betaalt het lesgeld voordat het nieuwe blok start. Zie onderstaand rooster voor de betaalmomenten.</p></div>
<div class="season" style="margin-top:50px">{b}</div>
<div class="note rv" style="margin-top:40px">{ic("info")}<p>Mocht uw kind later instromen in een blok, dan betaalt u enkel de resterende lessen in het lopende blok.</p></div>
</div></section>
<section class="band"><div class="wrap split">
<div class="rv"><h2>Hoe betaalt u?</h2><p>Betalingen dienen vóór aanvang van de zwemlessen te worden voldaan door middel van overmaken. Betalingen voor turbozwemmen dienen in één keer te worden voldaan.</p><p>De volledige afspraken leest u in onze <a href="{L("algemene-voorwaarden")}">algemene voorwaarden</a>.</p><div class="btns"><a class="btn" href="{L("tarieven")}">Bekijk de tarieven{ic("arr","arr")}</a><a class="btn ghost" href="{L("rooster")}">Jaarrooster</a></div></div>
<div class="media rv d1"><div class="frame" style="aspect-ratio:4/3"><img src="{A("img/diploma-en-shirt-800.webp")}" alt="Zwemdiploma's en shirt van The Talents" width="800" height="600" loading="lazy"></div></div>
</div></section>
{cta()}'''

# ----- ROOSTER (Google Calendar iframe, as on the current site)
GCAL = "https://calendar.google.com/calendar/embed?height=600&wkst=2&ctz=Europe%2FAmsterdam&showPrint=0&showCalendars=0&mode=AGENDA&showTz=0&src=YWQ5MzliMzU4N2JiMDUzNzJiYmE3NWExYzQ0NzEwOTkyOTk3NWFkZjkzMzNlYTg4OGRiZDQ4YTA2ZDM3MDA3MUBncm91cC5jYWxlbmRhci5nb29nbGUuY29t&color=%23f6bf26"
@reg("rooster", "Rooster", "Jaarrooster Zwemschool The Talents, zwemprogramma seizoen 2026-2027. Lesdagen maandag, zaterdag en zondag. Lestijden, lesvrije dagen en agenda.")
def p_rooster():
    rows = [
     ("Zwem-ABC beginners","Ondiep",["15:00 – 18:00","12:00 – 17:45","14:30 – 18:00"]),
     ("Zwem-ABC gevorderd","Diep",["16:45 – 18:15","15:45 – 17:45","16:15 – 18:15"]),
     ("Peuterzwemmen","",["15:00 – 18:00","12:00 – 17:45","14:30 – 18:00"]),
     ("Snorkelen en zwemvaardigheid","1, 2 & 3",[None,"16:45 – 17:45","16:15 – 18:15"]),
    ]
    days = ["Maandag","Zaterdag","Zondag"]
    tr = "".join(f'<tr><th scope="row">{t}{f"<small>{s}</small>" if s else ""}</th>' + "".join(f'<td data-l="{days[i]}">' + (f'<span class="pill">{ic("clock")}{v}</span>' if v else '<span class="none">Geen lessen</span>') + "</td>" for i,v in enumerate(vals)) + "</tr>" for t,s,vals in rows)
    free = ["21, 25, 26 en 27 december","8, 28 en 29 maart","15, 16 en 17 mei"]
    fr = "".join(f'<li>{ic("cal")}{x}</li>' for x in free)
    return f'''{phero("Jaarrooster","Zwemprogramma seizoen 2026-2027. Lesdagen: maandag, zaterdag en zondag.",[(None,"Rooster")],"Seizoen 2026-2027")}
<section class="band" style="padding-top:clamp(20px,3vw,40px)"><div class="wrap">
<div class="sh rv"><h2>Zwemprogramma seizoen 2026-2027</h2><p class="lead">Lesdagen: maandag, zaterdag en zondag.</p></div>
<div class="rv"><table class="tt"><caption class="sr">Lestijden per programma en lesdag</caption><thead><tr><th scope="col">Programma</th>{"".join(f'<th scope="col">{d}</th>' for d in days)}</tr></thead><tbody>{tr}</tbody></table></div>
<div class="note rv">{ic("info")}<p>Mocht uw kind later instromen, dan betaalt u enkel de overige lessen in het lopende blok.</p></div>
</div></section>
<div class="rope aqua" aria-hidden="true"></div>
<section class="band pool"><div class="wrap split" style="align-items:start">
<div class="rv"><p class="kicker">Lesvrije dagen</p><h2>Geen les op deze dagen</h2><p class="lead">Op de onderstaande dagen zijn er geen zwemlessen.</p><ul class="chips mt">{fr}</ul></div>
<div class="embed rv d1"><iframe src="{GCAL}" title="Agenda Zwemschool The Talents" height="600" loading="lazy" scrolling="no"></iframe>
<div class="fb"><div class="bub">{ic("cal")}</div><h3>Agenda van The Talents</h3><p>Op de live website ziet u hier de actuele Google Agenda met alle lesdagen en bijzonderheden. In deze preview wordt de agenda niet geladen.</p><a class="btn aqua" href="{GCAL.replace("/embed?","/embed?")}">Open de agenda{ic("ext")}</a></div></div>
</div></section>
{cta()}'''

# ----- DOELGROEPEN
@reg("doelgroepen", "Doelgroepen", "Leren zwemmen met vertrouwen bij Zwemschool The Talents. ENVOZ-diploma's die wereldwijd erkend zijn. Zwem-ABC, peuterzwemmen en specifieke doelgroepen.")
def p_doel():
    cards = [
     ("zwem-abc","Zwem-ABC","De basis voor zwemveiligheid: diploma A, B en C.","abc"),
     ("peuterzwemmen","Peuterzwemmen","Spelenderwijs watervrij worden, vanaf 3,5 jaar.","child"),
     ("specifieke-doelgroepen","Specifieke doelgroepen","Zwemvaardigheid 1, 2 en 3, snorkelen en speciaal onderwijs.","mask"),
    ]
    c = "".join(f'<a class="card lnk rv d{i}" href="{L(s)}"><span class="ic" style="color:var(--aqua)">{ic(icn)}</span><h3>{t}</h3><p>{d}</p><span class="tlink">Bekijk {t.lower()}{ic("arr")}</span></a>' for i,(s,t,d,icn) in enumerate(cards))
    return f'''{phero("Doelgroepen","Zwemschool The Talents – leren zwemmen met vertrouwen.",[(None,"Doelgroepen")],"Voor ieder kind")}
<section class="band" style="padding-top:clamp(20px,3vw,40px)"><div class="wrap split">
<div class="rv">
<h2>Leren zwemmen met vertrouwen</h2>
<p>Bij Zwemschool The Talents krijgt ieder kind de kans om op een veilige, prettige en professionele manier te leren zwemmen. Dankzij onze samenwerking met ENVOZ krijgt jouw kind niet alleen een diploma, maar een waardevol bewijs van echte zwemvaardigheid – overal ter wereld.</p>
<div class="card" style="background:var(--navy);color:#E8EEFF;border-color:var(--navy);margin:24px 0"><h3 style="color:#fff">ENVOZ-diploma’s zijn wereldwijd erkend!</h3><p style="color:#C9D5FF">De diploma’s die wij uitreiken worden uitgegeven via ENVOZ, aangesloten bij de International Federation of Swimming Teachers’ Associations (IFSTA). Dit betekent dat jouw kind een diploma ontvangt dat in veel landen erkend wordt – ideaal voor expatgezinnen of gezinnen die regelmatig reizen.</p></div>
<p>Heb je vragen over welk traject het beste bij jouw kind past? <a href="{L("contact")}">Neem gerust contact met ons op</a> – we denken graag met je mee.</p>
</div>
<div class="media rv d1"><div class="frame" style="aspect-ratio:4/3"><img src="{A("img/diploma-en-shirt-800.webp")}" alt="ENVOZ zwemdiploma's en een shirt van The Talents" width="800" height="600" loading="lazy"></div><div class="tag">ENVOZ &amp; IFSTA<small>Wereldwijd erkend</small></div></div>
</div></section>
<section class="band pool"><div class="wrap"><div class="sh rv"><h2>Kies het traject dat past</h2></div><div class="grid g3">{c}</div></div></section>
{cta()}'''

# ----- ZWEM-ABC
@reg("zwem-abc", "Zwem-ABC", "Zwem-ABC bij Zwemschool The Talents: diploma A, B en C. De basis voor veilig en zelfverzekerd zwemmen. Zwemles ABC regulier vanaf €17 per les.")
def p_abc():
    dips = [("A","Diploma A","Dit is het eerste officiële zwemdiploma en een belangrijke mijlpaal. Kinderen leren hier de basisvaardigheden zoals drijven, onder water gaan, oriënteren, klimmen uit het water en natuurlijk de basis van schoolslag en rugslag."),
            ("B","Diploma B","Tijdens deze lessen worden de vaardigheden van diploma A uitgebreid. Kinderen krijgen meer uithoudingsvermogen, leren veilig zwemmen met kleding aan en verbeteren hun techniek."),
            ("C","Diploma C","Diploma C sluit het Zwem-ABC af. Hiermee toont het kind aan dat het veilig kan zwemmen in situaties die vergelijkbaar zijn met open water (zoals recreatieplassen of meren zonder stroming). Oriëntatie, zelfredzaamheid en zwemmen in moeilijke omstandigheden staan centraal.")]
    d = "".join(f'<div class="step rv d{i}"><div class="disc">{k}</div><div><h3>{t}</h3><p>{x}</p></div></div>' for i,(k,t,x) in enumerate(dips))
    return f'''{phero("Zwem-ABC","De basis voor zwemveiligheid: drie diploma’s voor veilig en zelfverzekerd zwemmen, in het zwembad én in open water.",[("doelgroepen","Doelgroepen"),(None,"Zwem-ABC")],"Diploma A, B en C")}
<section class="band" style="padding-top:clamp(20px,3vw,40px)"><div class="wrap split" style="align-items:start">
<div class="rv"><h2>Zwem-ABC – de basis voor zwemveiligheid</h2><p class="lead">Het Zwem-ABC bestaat uit drie diploma’s: A, B en C. Deze vormen samen een stevige basis voor veilig en zelfverzekerd zwemmen, zowel in zwembaden als in open water.</p>
<div class="frame mt" style="aspect-ratio:3/2"><img src="{A("img/zwembad-banen.webp")}" alt="Kinderen zwemmen baantjes tijdens de zwemles" width="354" height="234" loading="lazy"></div></div>
{price(P["abc"])}
</div></section>
<div class="rope aqua" aria-hidden="true"></div>
<section class="band pool"><div class="wrap">
<div class="sh c rv"><h2>Drie diploma’s, één doel</h2><p class="lead">Van de eerste slagen tot zwemmen in situaties zoals open water.</p></div>
<div class="route r3">{d}</div>
<div class="btns" style="justify-content:center"><a class="btn aqua" href="{L("specifieke-doelgroepen")}">Na het ABC: zwemvaardigheid{ic("arr","arr")}</a></div>
</div></section>
{cta()}'''

# ----- PEUTERZWEMMEN
@reg("peuterzwemmen", "Peuterzwemmen", "Peuterzwemmen bij Zwemschool The Talents vanaf 3,5 jaar: spelenderwijs watervrij worden in kleine groepen. €14 per les van 30 minuten.")
def p_peuter():
    acts = ["Samen door het water lopen","Bellen blazen in het water","Oefenen met kopje onder gaan","Nat gespetterd worden","Drijven op de rug en buik","Van buik naar rug draaien en andersom","Uit het water op de kant klimmen","Zelf van de kant in het water springen","Op en over een mat klimmen","Vallen en opstaan met diverse voortbewegingsvormen","Zwemmen als een hondje (puppyzwemmen)","Zwemslagen (op de rug en buik)"]
    ch = "".join(f'<li>{ic("check")}{a}</li>' for a in acts)
    qa = [("Wat als je kind bang is voor water?","Als je kind zo bang is voor water dat hij niet eens in de douche of in bad wil, is peuterzwemmen een uitstekende manier om die angst te overwinnen. Het speelse karakter maakt het minder eng en helpt je kind om stap voor stap watervrij te worden."),
          ("Peuterzwemmen versus zwemles","Bij peuterzwemmen leert je kind ook de zwemslagen, duiken en watertrappen. Deze vaardigheden komen aan bod op het moment dat een kind volledig watervrij is. Een verschil met reguliere zwemlessen is dat de kinderen daar ouder zijn dan bij het peuterzwemmen."),
          ("Waarom is peuterzwemmen nuttig?","Hoe eerder een kind veilig is in het water, hoe beter. Hoewel kinderen pas vanaf vier à vijf jaar echt kunnen leren zwemmen, is het belangrijk om peuters al te leren zich veilig te bewegen in en om het water, aangezien verdrinking vooral voorkomt bij kinderen onder de vier jaar. Bovendien geeft peuterzwemmen kinderen een voorsprong, omdat ze al watervrij zijn."),
          ("Wie begeleidt peuterzwemmen?","Het peuterzwemmen wordt gegeven door gediplomeerde zweminstructeurs. Als team weten wij hoe wij een kind op een veilige manier watervrij kunnen maken en kennen we allerlei spelletjes die helpen bij de ontwikkeling van vaardigheden in het water.")]
    q = "".join(f'<article class="card rv d{i%3}"><h3>{t}</h3><p>{x}</p></article>' for i,(t,x) in enumerate(qa))
    return f'''{phero("Peuterzwemmen","Een speelse en begeleide wateractiviteit voor jonge kinderen, vanaf 3,5 jaar.",[("doelgroepen","Doelgroepen"),(None,"Peuterzwemmen")],"Vanaf 3,5 jaar")}
<section class="band" style="padding-top:clamp(20px,3vw,40px)"><div class="wrap split" style="align-items:start">
<div class="rv" style="position:relative">
<h2>Peuterzwemmen bij The Talents: wat is het?</h2>
<p class="lead">Peuterzwemmen is een speelse en begeleide wateractiviteit voor jonge kinderen. Ook bij deze groep draait het uiteindelijk om het aanleren van zwemslagen. Daarnaast vergroten wij de vaardigheden en zelfredzaamheid van jonge kinderen in het water.</p>
<div style="display:flex;gap:20px;align-items:flex-end;margin-top:20px"><img src="{A("img/jongen-zwembroek.webp")}" alt="Lachende jongen in zwembroek met zwembril" width="333" height="506" loading="lazy" style="width:160px"><p style="font:800 22px/1.25 var(--f-h);color:var(--navy);margin:0 0 20px">De focus van peuterzwemmen ligt op plezier.</p></div>
<img class="ball-deco" src="{A("img/strandbal.png")}" alt="" style="right:6%;top:-10px" width="69" height="69">
</div>
{price(P["peuter"])}
</div></section>
<div class="rope aqua" aria-hidden="true"></div>
<section class="band pool"><div class="wrap">
<div class="sh rv"><h2>Wat leert je kind bij peuterzwemmen?</h2><p class="lead">Een kind dat al gewend is aan het zwembad en spelen in het water leuk vindt, leert later makkelijker zwemmen. Enkele activiteiten tijdens een peuterzwemcursus zijn:</p></div>
<ul class="chips rv">{ch}</ul>
<div class="note rv">{ic("info")}<p>Bij het peuterzwemmen verdelen wij de groep in drie niveaus, op basis van de beginsituatie van uw kind. Zo leren wij uw kind de nodige vaardigheden aan.</p></div>
</div></section>
<section class="band"><div class="wrap"><div class="grid g2">{q}</div>
<p class="center mt" style="font:800 clamp(22px,2.4vw,28px)/1.3 var(--f-h);color:var(--navy);max-width:760px;margin-inline:auto">Bij The Talents zorgen we ervoor dat jouw kind zich veilig en vertrouwd voelt in het water, terwijl jullie samen genieten van deze bijzondere tijd.</p></div></section>
{cta()}'''

# ----- SPECIFIEKE DOELGROEPEN
@reg("specifieke-doelgroepen", "Specifieke doelgroepen", "Na het Zwem-ABC: Zwemvaardigheid 1, 2 en 3 en Snorkelen bij Zwemschool The Talents (€23 per les). Ook zwemles voor speciaal onderwijs met de Halliwick-methode.")
def p_spec():
    lv = [("Zwemvaardigheid 1","De kinderen leren nieuwe slagen zoals de samengestelde rugslag, maken langere afstanden en trainen op onderwatertechniek, duiken en keerpunten."),
          ("Zwemvaardigheid 2","In deze fase leren kinderen onder andere de vlinderslag, oriëntatie onder water, combinatieopdrachten en reddingsvaardigheden. De focus ligt op kracht, techniek en controle."),
          ("Zwemvaardigheid 3","Dit is het hoogste niveau binnen de zwemvaardigheidslijn. Kinderen beheersen inmiddels meerdere zwemslagen en voeren complexe zwemopdrachten uit. Ook wordt er getraind op elementair redden, synchroonzwemmen, overlevingstechnieken en zwemmen met hindernissen.")]
    l = "".join(f'<article class="card rv d{i}"><span class="num">Niveau {i+1}</span><h3>{t}</h3><p>{x}</p></article>' for i,(t,x) in enumerate(lv))
    m = [("Halliwick-methode","Gericht op ontspanning, evenwicht en vertrouwen in het water."),("Easy Swim vest","Ondersteunt kinderen bij een natuurlijke zwemhouding."),("Survival-aanpak","Leert kinderen wat ze moeten doen om zichzelf veilig te houden in het water.")]
    mm = "".join(f'<li><div><h3>{t}</h3><p>{x}</p></div></li>' for t,x in m)
    return f'''{phero("Specifieke doelgroepen","Na het Zwem-ABC stopt het leerproces niet: zwemvaardigheid, snorkelen en zwemles voor speciaal onderwijs.",[("doelgroepen","Doelgroepen"),(None,"Specifieke doelgroepen")],"Verder na het ABC")}
<section class="band" style="padding-top:clamp(20px,3vw,40px)"><div class="wrap"><div class="prices p2">{price(P["zv"])}{price(P["snorkel"])}</div></div></section>
<div class="rope aqua" aria-hidden="true"></div>
<section class="band pool"><div class="wrap">
<div class="sh rv"><h2>Zwemvaardigheid 1, 2 en 3 – voor kinderen die verder willen</h2><p class="lead">Na het behalen van het Zwem-ABC stopt het leerproces niet. Veel kinderen vinden zwemmen zó leuk, dat ze door willen groeien. Bij Zwemschool The Talents bieden we daarom Zwemvaardigheid 1, 2 en 3 aan. Deze lessen zijn afwisselend, sportief en uitdagend — perfect voor kinderen die graag blijven leren in het water.</p></div>
<div class="lvl">{l}</div>
<div class="note rv">{ic("info")}<p><b>Meer dan alleen leren zwemmen.</b> Zwemvaardigheid is een uitstekende voorbereiding op vervolgdisciplines zoals wedstrijdzwemmen, waterpolo, snorkelen of lifesaving. Bovendien vergroot het het zelfvertrouwen van het kind in én rondom het water.</p></div>
</div></section>
<section class="band"><div class="wrap split">
<div class="rv"><p class="kicker">Onderwateroriëntatie</p><h2>Snorkeldiploma</h2><p>Het Snorkeldiploma (1, 2, 3) is een aanrader voor zwemmers die zich door willen ontwikkelen op onderwateroriëntatie.</p><p>Met de lessen voor dit diploma maken zwemmers kennis met de basisprincipes van het snorkelen en leren ze omgaan met de basisuitrusting en het toepassen van de juiste snorkeltechnieken.</p><div class="btns"><a class="btn" href="{L("inschrijven")}">Inschrijven{ic("arr","arr")}</a></div></div>
<div class="media rv d1"><div class="frame" style="aspect-ratio:1"><img src="{A("img/instructeur-met-leerling.webp")}" alt="Instructeur met leerling met zwembril aan de zwembadrand" width="768" height="768" loading="lazy"></div></div>
</div></section>
<section class="band deep"><div class="wrap split" style="align-items:start">
<div class="rv"><p class="kicker">Extra ondersteuning</p><h2>Speciaal onderwijs</h2><p class="lead">Onze zwemlessen zijn ontwikkeld voor kinderen die net wat extra ondersteuning kunnen gebruiken. We bieden een veilige, rustige omgeving waarin elk kind op zijn eigen tempo kan groeien.</p><p>Samen zorgen deze methodes voor een speelse, veilige en effectieve zwemervaring.</p>
<div class="btns"><a class="btn" href="https://www.zwemschooldeduikelaar.nl/">In samenwerking met Zwemschool De Duikelaar{ic("ext")}</a></div></div>
<div class="rv d1"><h3 style="margin-bottom:16px">We werken met drie belangrijke leervormen</h3><ol class="track">{mm}</ol></div>
</div></section>
{cta()}'''

# ----- REGULIER
@reg("regulier", "Regulier zwemmen", "Reguliere zwemles bij Zwemschool The Talents: lessen van 45 minuten in kleine groepen, op eigen tempo naar zwemdiploma A, B of C.")
def p_reg():
    return f'''{phero("Regulier","Ontdek het zwemavontuur bij Zwemschool The Talents.",[(None,"Zwemlespakketten"),(None,"Regulier")],"Zwemlespakket")}
<section class="band" style="padding-top:clamp(20px,3vw,40px)"><div class="wrap split">
<div class="rv">
<h2>Ontdek het zwemavontuur</h2>
<p class="lead">Bij The Talents geloven we dat elk kind uniek is en op zijn eigen tempo leert. Daarom creëren we een veilige, stimulerende omgeving waar kinderen spelenderwijs leren zwemmen – met plezier als uitgangspunt en zelfvertrouwen als doel.</p>
<h3 class="mt">Leren zwemmen op maat</h3>
<p>Onze zwemlessen duren 45 minuten en zijn zo ingericht dat elk kind maximaal profiteert van de tijd in het water. Door kleine groepen en persoonlijke aandacht bouwen we stap voor stap aan de zwemvaardigheden, van de eerste kennismaking tot het vol trots behalen van een zwemdiploma.</p>
<p>We begeleiden kinderen naar hun zwemdiploma A, B of C, afhankelijk van hun niveau en ontwikkeling. In plaats van standaardtrajecten geloven wij in maatwerk: sommige kinderen hebben meer tijd nodig, anderen gaan juist sneller. En dat is helemaal oké.</p>
<p>Bekijk de prijzen op de pagina <a href="{L("tarieven")}">tarieven</a>.</p>
<ul class="ticks"><li>Zwemlessen van 45 minuten</li><li>Kleine groepen en persoonlijke aandacht</li><li>Op weg naar diploma A, B of C</li></ul>
<div class="btns"><a class="btn" href="{L("inschrijven")}">Inschrijven{ic("arr","arr")}</a><a class="btn ghost" href="{L("tarieven")}">Tarieven</a></div>
</div>
<div class="media rv d1"><div class="frame" style="aspect-ratio:1"><img src="{A("img/kinderen-zwemles-groep.webp")}" alt="Kinderen juichen in het zwembad tijdens de reguliere zwemles" width="800" height="800" loading="lazy"></div><div class="tag">45 minuten<small>per zwemles</small></div></div>
</div></section>
{cta()}'''

# ----- TURBO
@reg("turbo-zwemmen", "Turbo zwemmen", "Turbo zwemmen bij Zwemschool The Talents: in kortere tijd naar het zwemdiploma, met diplomagarantie. Doe eerst de Talents-Test.")
def p_turbo():
    checks = ["Leeftijd (minimaal 5 jaar)","Zelfstandigheid in een groep","Concentratie en motivatie","Vertrouwdheid in het water (denk aan spetteren, onder water gaan, drijven)"]
    ck = "".join(f"<li>{c}</li>" for c in checks)
    pk = [("A","€850"),("B","€400"),("C","€400")]
    pkh = "".join(f'<div class="blk rv d{i}" style="margin-top:0"><span class="n" style="margin:0 auto 12px;background:var(--rasp)"><span>Pakket<b>{k}</b></span></span><h3>{v}</h3><p>Lesgeld pakket {k}</p></div>' for i,(k,v) in enumerate(pk))
    return f'''{phero("Turbo zwemmen","Snel en verantwoord naar het zwemdiploma met het Turbo Zwemprogramma van The Talents.",[(None,"Zwemlespakketten"),(None,"Turbo zwemmen")],"Versneld traject")}
<section class="band" style="padding-top:clamp(20px,3vw,40px)"><div class="wrap split">
<div class="rv">
<h2>Snel en verantwoord met Turbo Zwemmen</h2>
<p class="lead">Wil je dat jouw kind in een kortere periode zijn of haar diploma haalt? Dan is het Turbo Zwemprogramma van The Talents een uitstekende keuze. Dit is een versnelde, intensieve route waarin kinderen op een speelse maar doelgerichte manier worden klaargestoomd voor hun diploma.</p>
<div class="grid g2 mt">
<div class="card" style="padding:22px"><span class="ic" style="color:var(--rasp)">{ic("bolt")}</span><h4>Versnelde aanpak</h4><p>Zonder concessies aan kwaliteit.</p></div>
<div class="card" style="padding:22px"><span class="ic" style="color:var(--rasp)">{ic("heart")}</span><h4>Diplomagarantie</h4><p>Is je kind er nog niet klaar voor na het traject? Dan mag hij of zij kosteloos door blijven lessen tot het diploma behaald is.</p></div>
</div></div>
<div class="media rv d1"><div class="frame" style="aspect-ratio:1"><img src="{A("img/instructeur-met-leerling.webp")}" alt="Instructeur begeleidt een leerling tijdens het turbo zwemprogramma" width="768" height="768" loading="lazy"></div><div class="tag">Diplomagarantie<small>Kosteloos doorlessen</small></div></div>
</div></section>
<section class="band deep"><div class="wrap split" style="align-items:start">
<div class="rv"><p class="kicker">De Talents-Test</p><h2>Klaar voor Turbo? Doe de Talents-Test</h2><p class="lead">Niet elk kind is direct geschikt voor het Turbo Zwemprogramma – en dat is prima. Daarom plannen we vooraf altijd een korte zwemcheck. Zo kijken we samen of je kind voldoende waterervaring heeft en klaar is voor deze uitdaging.</p></div>
<div class="rv d1"><h3>We letten onder andere op:</h3><ul class="ticks">{ck}</ul>
<p class="mt" style="color:#C9D5FF">Het afnemen van een pakket gebeurt altijd in overleg met Zwemschool The Talents. Op basis van een persoonlijk advies kijken we samen welk traject het beste past bij uw kind.</p>
<p style="color:#C9D5FF">Heeft uw kind al een zwemdiploma behaald bij een andere zwemorganisatie? Dan plannen we eerst een zwemtest in om het juiste instapniveau te bepalen.</p></div>
</div></section>
<section class="band pool"><div class="wrap">
<div class="sh c rv"><h2>Lesgeld pakketten</h2></div>
<div class="grid g3" style="max-width:900px;margin-inline:auto">{pkh}</div>
<div class="btns" style="justify-content:center"><a class="btn" href="{L("aanmelden-proefles")}">Plan de Talents-Test{ic("arr","arr")}</a><a class="btn ghost" href="{A("downloads/Voorwaarden-deelname-ABC-pakketten.docx")}" download>{ic("dl")}Voorwaarden pakketten</a></div>
</div></section>
{cta()}'''

# ----- VAKANTIE
@reg("vakantie-zwemmen", "Vakantie zwemmen", "Vakantie zwemmen bij Zwemschool The Talents: intensieve zwemcursussen in de schoolvakanties, ongeveer 120 minuten per dag, met en zonder diplomagarantie.")
def p_vak():
    return f'''{phero("Vakantie zwemmen","Ook tijdens de schoolvakanties blijft Zwemschool The Talents in beweging!",[(None,"Zwemlespakketten"),(None,"Vakantie zwemmen")],"Schoolvakanties")}
<section class="band" style="padding-top:clamp(20px,3vw,40px)"><div class="wrap split">
<div class="rv">
<h2>Vakantie Zwemmen bij The Talents</h2>
<p class="lead">Wij organiseren intensieve zwemcursussen voor kinderen die in korte tijd flinke stappen willen zetten richting hun zwemdiploma.</p>
<p>Onze Vakantie Zwemweken zijn ideaal voor gezinnen die de vrije dagen optimaal willen benutten en hun kind extra ondersteuning willen bieden in het zwemtraject. Tijdens deze weken volgen kinderen meerdere dagen achter elkaar zwemlessen van ongeveer 120 minuten per dag, onder begeleiding van onze deskundige instructeurs.</p>
<p>Er zijn verschillende lespakketten beschikbaar – zowel mét als zonder diplomagarantie – afgestemd op het niveau van het kind. Ook huidige deelnemers aan onze reguliere of turbozwemlessen kunnen zich hiervoor aanmelden.</p>
<div class="note warn">{ic("info")}<p><b>Let op:</b> de vakantiecursussen gaan alleen door bij voldoende aanmeldingen én beschikbare zwemwatercapaciteit.</p></div>
</div>
<div class="media rv d1"><div class="frame" style="aspect-ratio:1"><img src="{A("img/kinderen-zwemles-groep.webp")}" alt="Kinderen genieten van een intensieve vakantiezwemcursus" width="800" height="800" loading="lazy"></div><div class="tag">± 120 minuten<small>per dag</small></div><img class="ball-deco" src="{A("img/strandbal.png")}" alt="" style="left:-20px;top:-24px" width="69" height="69"></div>
</div></section>
<section class="band pool"><div class="wrap">
<div class="sh rv"><p class="kicker">Programma en planning</p><h2>Wanneer hoort u de data?</h2><p class="lead">Het definitieve programma voor elke schoolvakantie wordt ongeveer een maand van tevoren gecommuniceerd via:</p></div>
<div class="grid g3">
<div class="card rv"><span class="ic" style="color:var(--aqua)">{ic("mail")}</span><h3>E-mail</h3><p>In uw inbox, zodra het programma vaststaat.</p></div>
<div class="card rv d1"><span class="ic" style="color:#25D366">{WA_SVG}</span><h3>WhatsApp</h3><p>Rechtstreeks op uw telefoon.</p></div>
<div class="card rv d2"><span class="ic" style="color:var(--blue)">{ic("grid")}</span><h3>Wescore</h3><p>Ons eigen platform.</p></div>
</div>
<div class="note rv">{ic("info")}<p>Zolang de data nog niet zijn gedeeld via deze kanalen, is deelname nog onder voorbehoud.</p></div>
</div></section>
{cta()}'''

# ----- CONTACT (Google Maps iframe + form)
MAPS = "https://maps.google.com/maps?q=snelliuslaan%201%2C%20Badhoevedorp&t=m&z=15&output=embed&iwloc=near"
def form_html(kind):
    phone_req = kind == "proefles"
    ph = f'''<div class="field"><label for="tel-{kind}">Telefoonnummer{' <span class="req">*</span>' if phone_req else ''}</label><input id="tel-{kind}" name="telefoon" type="tel" autocomplete="tel" inputmode="tel" {'required' if phone_req else ''}><p class="err">Vul een geldig telefoonnummer in.</p></div>'''
    msg_label = "Specifieke wensen en/of opmerkingen" if kind == "proefles" else "Reactie of bericht"
    btn = "Aanmelden" if kind == "proefles" else "Verzenden"
    return f'''<form class="form rv" data-form="{kind}" action="{A("verzenden.php")}" method="post" novalidate>
<input type="hidden" name="formulier" value="{kind}">
<div class="hp" aria-hidden="true"><label for="website-{kind}">Website</label><input id="website-{kind}" name="website" tabindex="-1" autocomplete="off"></div>
<div class="fgrid">
<div class="field"><label for="vn-{kind}">Voornaam <span class="req">*</span></label><input id="vn-{kind}" name="voornaam" autocomplete="given-name" required><p class="err">Vul uw voornaam in.</p></div>
<div class="field"><label for="an-{kind}">Achternaam <span class="req">*</span></label><input id="an-{kind}" name="achternaam" autocomplete="family-name" required><p class="err">Vul uw achternaam in.</p></div>
<div class="field"><label for="em-{kind}">E-mail <span class="req">*</span></label><input id="em-{kind}" name="email" type="email" autocomplete="email" required><p class="err">Vul een geldig e-mailadres in, bijvoorbeeld naam@voorbeeld.nl.</p></div>
{ph}
<div class="field full"><label for="msg-{kind}">{msg_label}</label><textarea id="msg-{kind}" name="bericht"></textarea></div>
</div>
<button class="btn" type="submit">{btn}{ic("arr","arr")}</button>
<p class="small">Wij gebruiken uw gegevens alleen om contact met u op te nemen. Lees onze <a href="{L("privacyverklaring-zwemschool-the-talents")}">privacyverklaring</a>.</p>
<div class="fmsg" role="status" aria-live="polite"></div>
</form>'''

@reg("contact", "Contact", "Neem contact op met Zwemschool The Talents, Snelliuslaan 1, 1171 CZ Badhoevedorp. Bel 06 27 088 616 of mail info@the-talents.nl.")
def p_contact():
    return f'''{phero("Contact","Heeft u vragen? Neem dan gerust contact met ons op door te bellen, te mailen of door gebruik te maken van het contactformulier.",[(None,"Contact")],"Wij helpen u graag")}
<section class="band" style="padding-top:clamp(20px,3vw,40px)"><div class="wrap split" style="align-items:start">
<div class="stack">
<div class="rv"><h2>Heeft u vragen?</h2><p class="lead">Neem dan gerust contact met ons op door te bellen, mailen of door gebruik te maken van het contactformulier.</p></div>
<div class="cinfo rv d1">
<a class="ci" href="https://www.google.com/maps/search/?api=1&query=Snelliuslaan+1+1171+CZ+Badhoevedorp"><span class="i">{ic("pin")}</span><span><b>Adres</b><span>{ADDR}</span></span></a>
<a class="ci" href="tel:{PHONE}"><span class="i">{ic("phone")}</span><span><b>Telefoonnummer</b><span>{PHONE_H}</span></span></a>
<a class="ci" href="mailto:{MAIL}"><span class="i">{ic("mail")}</span><span><b>E-mailadres</b><span>{MAIL}</span></span></a>
<a class="ci" href="{WA}"><span class="i" style="color:#25D366">{WA_SVG}</span><span><b>WhatsApp</b><span>Stuur ons een bericht</span></span></a>
</div>
<div class="rv d2"><h3>Volg ons</h3><div class="socials"><a href="{FB}" aria-label="Facebook" style="background:var(--navy)">{FB_SVG}</a><a href="{IG}" aria-label="Instagram" style="background:var(--navy)">{IG_SVG}</a></div></div>
</div>
<div><h2 class="rv" style="font-size:clamp(26px,3vw,34px)">Contactformulier</h2>{form_html("contact")}</div>
</div></section>
<section class="band pool"><div class="wrap">
<div class="embed rv"><iframe src="{MAPS}" title="Kaart: Zwemschool The Talents, Snelliuslaan 1, Badhoevedorp" height="460" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe>
<div class="fb"><div class="bub">{ic("pin")}</div><h3>{ADDR}</h3><p>Op de live website ziet u hier de Google Maps-kaart met onze locatie. Parkeren is gratis.</p><a class="btn aqua" href="https://www.google.com/maps/search/?api=1&query=Snelliuslaan+1+1171+CZ+Badhoevedorp">Route plannen{ic("ext")}</a></div></div>
</div></section>
{cta()}'''

@reg("aanmelden-proefles", "Aanmelden voor proefles", "Meld uw kind vrijblijvend aan voor een proefles bij Zwemschool The Talents. Zwemles in kleine groepjes met ervaren, gediplomeerde docenten.")
def p_proef():
    return f'''{phero("Aanmelden voor proefles","Vrijblijvend aanmelden voor een proefles. Wij nemen contact met u op om een moment in te plannen.",[(None,"Aanmelden proefles")],"Kom kennismaken")}
<section class="band" style="padding-top:clamp(20px,3vw,40px)"><div class="wrap split wide" style="align-items:start">
<div><h2 class="rv">Vrijblijvend aanmelden voor een proefles</h2>{form_html("proefles")}</div>
<aside class="stack">
<div class="media rv d1"><div class="frame" style="aspect-ratio:4/3"><img src="{A("img/team-the-talents-640.webp")}" alt="Instructeurs van The Talents bij het zwembad" width="640" height="666" loading="lazy" style="object-position:center 30%"></div></div>
<div class="card rv d2"><h3>Waarom een proefles?</h3><ul class="ticks"><li>Kennismaken met onze instructeurs</li><li>Wij bepalen het niveau van uw kind</li><li>Daarna kiest u het pakket dat past</li></ul></div>
<div class="note rv d3">{ic("info")}<p>Liever direct inschrijven? Dat kan via het <a href="{L("inschrijven")}">online inschrijfformulier</a>.</p></div>
</aside>
</div></section>'''

# ----- LEGAL
VW = [
 ("Algemeen","Deze algemene voorwaarden zijn van toepassing op alle overeenkomsten tussen Zwemschool The Talents en de ouders/verzorgers van het ingeschreven kind, hierna te noemen: u. De voorwaarden zijn van toepassing op de totstandkoming, de inhoud en de uitvoering van alle overeenkomsten. Afwijkingen van deze algemene voorwaarden zijn uitsluitend geldig indien deze door Zwemschool The Talents uitdrukkelijk en schriftelijk zijn aanvaard. Eerder gedateerde algemene voorwaarden worden door dit exemplaar vervangen."),
 ("Activiteiten","Zwemschool The Talents verzorgt zwemlessen aan kinderen met als doel het behalen van de zwemdiploma’s A, B en C, conform de normen en richtlijnen van ENVOZ."),
 ("Inschrijving","Inschrijving dient online te gebeuren via het inschrijfformulier op de website. De inschrijfkosten bedragen €30,-. Kinderen kunnen worden ingeschreven vanaf een leeftijd van 3,5 jaar. Indien er sprake is van een wachtlijst, wordt u telefonisch of per e-mail geïnformeerd zodra er plaats beschikbaar is."),
 ("Pakket zwemmen (turbozwemmen)","De kosten voor turbozwemmen zijn eenmalig. Bij dit pakket geldt een diplomagarantie van minimaal 3 maanden en maximaal 8 maanden voor diploma A. Voor diploma B en C geldt een maximale garantietermijn van 3 maanden. De exacte voorwaarden verschillen per pakket en worden voorafgaand aan de start gecommuniceerd.|Bij het missen van meer dan 3 lessen vervalt de diplomagarantie, met uitzondering van langdurige afwezigheid wegens ziekte.|De kosten zijn exclusief administratiekosten. De afzwemkosten bedragen €25,- per diploma en zijn bij het afzwemmen verschuldigd."),
 ("Zwemlessen en lesgeld","Zwemlessen duren 45 minuten of 60 minuten, afhankelijk van het pakket dat u afneemt. Het lesgeld is afhankelijk van het gekozen pakket. Voor de actuele tarieven verwijzen wij u naar de pagina ‘Tarieven’ op de website."),
 ("Verzuim en inhaallessen","Afmelding van zwemlessen dient minimaal 24 uur voorafgaand aan de les te gebeuren via de applicatie.|Bij tijdige afmelding ontvangt u een tegoed. Per zwemseizoen kunnen maximaal twee tegoeden worden opgebouwd. Dit kan zelf worden ingepland via de applicatie WESCORE, op basis van beschikbaarheid.|Bij niet-tijdige afmelding vervalt het recht op tegoed of inhalen. Indien lessen door Zwemschool The Talents worden geannuleerd, kunnen deze worden ingehaald. Zwemschool The Talents behoudt zich het recht voor om lestijden te wijzigen.|Het is belangrijk dat het pasje bij iedere les wordt gescand, wij kunnen de absentie niet doen.|Bent u vergeten het pasje te scannen of is het pasje vergeten? Dan worden de lesuren als minuren geregistreerd.|Bij 2 minuren is inhalen niet meer mogelijk.|Daarnaast kan het niet scannen van het pasje de voortgang van uw kind niet correct in de app verwerken. Om die reden houden wij de voortgang ook schriftelijk bij."),
 ("Betalingen","Betalingen dienen voor aanvang van de zwemlessen te worden voldaan door middel van overmaken. Betalingen voor turbozwemmen dienen in één keer te worden voldaan.|Alle tarieven op de website zijn exclusief inschrijf- en afzwemkosten. Zwemschool The Talents behoudt zich het recht voor tarieven te wijzigen. Indien betaling uitblijft, kan deelname aan de zwemlessen worden beëindigd."),
 ("Opzegging en restitutie","Opzegging dient schriftelijk of per e-mail te gebeuren en minimaal één zwemblok vóór afloop van de lopende periode. Er vindt geen restitutie van reeds betaalde gelden plaats."),
 ("Verlenging","Het lidmaatschap wordt tot wederopzegging automatisch per kwartaal verlengd."),
 ("Aansprakelijkheid","Zwemschool The Talents is niet aansprakelijk voor het niet doorgaan van lessen als gevolg van overmacht.|De aansprakelijkheid wegens toerekenbare tekortkomingen is beperkt tot vergoeding van directe schade en maximaal tot het door de verzekering uitgekeerde bedrag.|Verdere aansprakelijkheid, waaronder verlies of diefstal van eigendommen en schade door gebruik van het zwembad, is uitgesloten.|Schade dient uiterlijk binnen 14 dagen na het ontstaan per aangetekende brief te worden gemeld."),
 ("Zwemnormen en veiligheid","Zwemschool The Talents diplomeert conform de ENVOZ-normen. Leerlingen worden geselecteerd voor proefzwemmen op basis van niveau.|Eventuele medische of lichamelijke beperkingen dienen bij inschrijving te worden gemeld. Zwemschool The Talents is niet aansprakelijk voor schade voortvloeiend uit niet-gemelde risico’s."),
 ("Klachten en geschillen","Klachten kunnen per e-mail worden ingediend via info@the-talents.nl.|Op alle overeenkomsten is Nederlands recht van toepassing. Geschillen worden uitsluitend voorgelegd aan de bevoegde rechter in het arrondissement waar Zwemschool The Talents is gevestigd."),
 ("Privacy","Persoonsgegevens worden uitsluitend gebruikt voor de eigen administratie van Zwemschool The Talents en niet aan derden verstrekt."),
 ("Slotbepalingen","Door akkoord te gaan met deze voorwaarden verklaart u deze te hebben ontvangen, gelezen en geaccepteerd. Bij het niet naleven van deze voorwaarden behoudt Zwemschool The Talents zich het recht voor de zwemlessen per direct te beëindigen."),
]
def legal(items):
    toc = "".join(f'<li><a href="#art-{i}">{t}</a></li>' for i,(t,_) in enumerate(items,1))
    body = ""
    for i,(t,x) in enumerate(items,1):
        body += f'<h2 id="art-{i}">{i}. {t}</h2>' + "".join(p if p.startswith("<") else f"<p>{p}</p>" for p in x.split("|"))
    return f'<div class="legal"><nav class="toc" aria-label="Inhoud"><h4>Inhoud</h4><ol>{toc}</ol></nav><article class="prose">{body}</article></div>'

@reg("algemene-voorwaarden", "Algemene voorwaarden", "Algemene voorwaarden van Zwemschool The Talents: inschrijving, lesgeld, verzuim en inhaallessen, betalingen, opzegging en aansprakelijkheid.")
def p_vw():
    return f'''{phero("Algemene voorwaarden","De afspraken tussen Zwemschool The Talents en ouders/verzorgers, overzichtelijk op één plek.",[(None,"Algemene voorwaarden")])}
<section class="band" style="padding-top:clamp(20px,3vw,40px)"><div class="wrap">{legal(VW)}</div></section>'''

def ul(items): return "<ul>" + "".join(f"<li>{x}</li>" for x in items) + "</ul>"
PV = [
 ("Inleiding","Zwemschool The Talents hecht grote waarde aan de bescherming van persoonsgegevens van ouders, verzorgers en kinderen. In deze privacyverklaring leggen wij uit welke persoonsgegevens wij verzamelen, waarom wij deze gegevens verwerken en hoe wij hiermee omgaan.|Wij verwerken persoonsgegevens zorgvuldig en in overeenstemming met de Algemene Verordening Gegevensbescherming (AVG).|Deze privacyverklaring is van toepassing op alle diensten van Zwemschool The Talents, waaronder onze website, inschrijfformulieren, zwemlessen en communicatie via e-mail, telefoon en digitale systemen."),
 ("Welke persoonsgegevens verwerken wij?","<h3>Gegevens van ouders/verzorgers</h3>|"+ul(["Voor- en achternaam","Adresgegevens","E-mailadres","Telefoonnummer","Betaal- en facturatiegegevens"])+"|<h3>Gegevens van kinderen</h3>|"+ul(["Naam","Geboortedatum / leeftijd","Zwemervaring","Eventuele bijzonderheden of ondersteuningsbehoeften","Medische informatie (uitsluitend indien vrijwillig verstrekt)","Voortgangsgegevens in het leerlingvolgsysteem","Aanwezigheidsregistratie"])+"|<h3>Automatisch verzamelde gegevens via de website</h3>|"+ul(["IP-adres","Browser- en apparaatgegevens","Websitegebruik en statistieken (via cookies, indien van toepassing)"])+"|Wij verzamelen uitsluitend gegevens die noodzakelijk zijn voor het verzorgen van onze zwemlessen en dienstverlening."),
 ("Doeleinden van de gegevensverwerking","Wij verwerken persoonsgegevens voor de volgende doeleinden:|"+ul(["Het inschrijven en plannen van zwemlessen","Communicatie over lessen, wijzigingen en bijzonderheden","Het bijhouden van zwemvoortgang en prestaties","Administratie, facturatie en betalingen","Verbetering van onze dienstverlening","Het verzenden van belangrijke updates en serviceberichten","Veiligheid van kinderen tijdens de lessen"])+"|Wij verwerken nooit meer gegevens dan nodig is voor deze doelen."),
 ("Gebruik van externe systemen en tools","<h3>Contactformulieren</h3>|Gegevens die via onze websiteformulieren worden verzonden, worden beveiligd opgeslagen binnen onze websiteomgeving en per e-mail naar ons verzonden.|<h3>Leerlingvolgsysteem (We-Score)</h3>|Voor het registreren van:|"+ul(["zwemvoortgang","aanwezigheid","rapportages en certificaten"])+"|maken wij gebruik van We-Score.|We-Score verwerkt persoonsgegevens namens ons. Zwemschool The Talents blijft hierbij verwerkingsverantwoordelijke. Met deze partij is een verwerkersovereenkomst gesloten."),
 ("Rechtsgrond voor verwerking","Wij verwerken persoonsgegevens op basis van één of meer van de volgende grondslagen:|"+ul(["Toestemming (bij inschrijving)","Uitvoering van een overeenkomst (zwemlessen)","Wettelijke verplichtingen (administratie en belastingwetgeving)","Gerechtvaardigd belang (veiligheid, planning en kwaliteitsverbetering)"])),
 ("Bewaartermijnen","Wij bewaren persoonsgegevens niet langer dan noodzakelijk.|"+ul(["Les- en voortgangsgegevens: maximaal 2 jaar na beëindiging lessen","Administratieve gegevens: 7 jaar (fiscale bewaarplicht)","E-mails en contactformulieren: maximaal 1 jaar","Inschrijvingen zonder overeenkomst: maximaal 1 jaar"])+"|Daarna worden gegevens verwijderd of geanonimiseerd."),
 ("Delen van gegevens met derden","Wij delen persoonsgegevens uitsluitend wanneer dit noodzakelijk is voor onze dienstverlening, bijvoorbeeld met:|"+ul(["Leerlingvolgsysteem (We-Score)","Administratie/boekhouding","Websitehosting en beveiligde serveromgeving"])+"|Deze partijen verwerken gegevens alleen in onze opdracht en gebruiken deze niet voor eigen doeleinden. Met alle partijen zijn verwerkersovereenkomsten gesloten.|Persoonsgegevens worden nooit verkocht aan derden."),
 ("Beveiliging van persoonsgegevens","Wij nemen passende technische en organisatorische maatregelen om gegevens te beschermen, waaronder:|"+ul(["SSL-beveiligde website","Beveiligde opslag van gegevens","Beveiligde toegang tot systemen","Toegangsbeperkingen voor medewerkers","Regelmatige controles en updates"])),
 ("Uw rechten volgens de AVG","U heeft het recht om:|"+ul(["Uw gegevens in te zien","Gegevens te corrigeren","Gegevens te laten verwijderen","Bezwaar te maken tegen verwerking","Gegevens over te dragen (dataportabiliteit)","Toestemming in te trekken"])+"|Verzoeken kunt u indienen via onderstaande contactgegevens. Wij reageren binnen 30 dagen."),
 ("Cookies","Onze website kan gebruikmaken van functionele en analytische cookies om de website goed te laten werken en het gebruik te analyseren.|Indien wij tracking- of marketingcookies gebruiken, vragen wij hiervoor vooraf toestemming.|Meer informatie vindt u in ons cookiebeleid (indien van toepassing)."),
 ("Klachten","Heeft u een klacht over de verwerking van uw persoonsgegevens? Neem dan eerst contact met ons op.|Komt u er niet uit, dan kunt u een klacht indienen bij de Autoriteit Persoonsgegevens."),
 ("Contactgegevens",f"Zwemschool The Talents<br>Snelliuslaan 1<br>1171 CZ Badhoevedorp<br>Telefoon: <a href=\"tel:{PHONE}\">{PHONE_H}</a><br>E-mail: <a href=\"mailto:{MAIL}\">{MAIL}</a><br>Website: <a href=\"https://the-talents.nl/\">https://the-talents.nl/</a>"),
]
@reg("privacyverklaring-zwemschool-the-talents", "Privacyverklaring", "Privacyverklaring van Zwemschool The Talents: welke persoonsgegevens wij verwerken, waarom, hoe lang wij ze bewaren en wat uw rechten zijn volgens de AVG.")
def p_pv():
    return f'''{phero("Privacyverklaring","Zwemschool The Talents hecht grote waarde aan de bescherming van persoonsgegevens van ouders, verzorgers en kinderen.",[(None,"Privacyverklaring")])}
<section class="band" style="padding-top:clamp(20px,3vw,40px)"><div class="wrap">{legal(PV)}</div></section>'''

# ---------------------------------------------------------------- build
def build():
    os.makedirs(OUT, exist_ok=True)
    css = open(os.path.join(SRC,"assets","site.css"),encoding="utf-8").read() + "\n" + open(os.path.join(SRC,"assets","components.css"),encoding="utf-8").read()
    if MODE != "preview":
        for sub in ["img","downloads"]:
            shutil.copytree(os.path.join(SRC,sub), os.path.join(OUT,sub), dirs_exist_ok=True)
        os.makedirs(os.path.join(OUT,"assets"), exist_ok=True)
        shutil.copy(os.path.join(SRC,"assets","site.js"), os.path.join(OUT,"assets","site.js"))
        shutil.copy(os.path.join(ROOT,"verzenden.php"), os.path.join(OUT,"verzenden.php"))
    open(os.path.join(OUT,"assets","style.css"),"w",encoding="utf-8").write(css)
    urls = []
    for slug,(title,desc,fn,kw) in PAGES.items():
        ld = kw.get("ld")
        html = page(slug, title, desc, fn(), ld() if ld else None)
        if MODE == "preview":
            path = os.path.join(OUT, "index.html" if slug=="home" else f"{slug}.html")
        else:
            d = OUT if slug=="home" else os.path.join(OUT, slug)
            os.makedirs(d, exist_ok=True); path = os.path.join(d,"index.html")
        open(path,"w",encoding="utf-8").write(html)
        urls.append(DOMAIN + ("/" if slug=="home" else f"/{slug}/"))
    if MODE != "preview":
        sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"  <url><loc>{u}</loc></url>\n" for u in urls) + "</urlset>\n"
        open(os.path.join(OUT,"sitemap.xml"),"w").write(sm)
        open(os.path.join(OUT,"robots.txt"),"w").write(f"User-agent: *\nAllow: /\nSitemap: {DOMAIN}/sitemap.xml\n")
        shutil.copy(os.path.join(ROOT,"htaccess.txt"), os.path.join(OUT,".htaccess"))
    print(f"{MODE}: {len(PAGES)} pages -> {OUT}")

if __name__ == "__main__":
    build()
