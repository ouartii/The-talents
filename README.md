# Zwemschool The Talents – website (the-talents.nl)

## Live zetten (Cloud86 / Plesk)
1. Upload de **inhoud** van de map `dist/` naar `httpdocs/` (inclusief het verborgen bestand `.htaccess`).
2. De URL's zijn gelijk aan de huidige WordPress-site (`/tarieven/`, `/rooster/`, ...), dus geen SEO-verlies.
3. Formulieren (contact + proefles) versturen via `verzenden.php` naar info@the-talents.nl (PHP `mail()`).
   Zet in Plesk een mailbox/alias `website@the-talents.nl` aan of pas `$FROM` in `verzenden.php` aan.
4. Het We-Score inschrijfformulier werkt alleen op het domein the-talents.nl (CORS van We-Score).
5. Dien `https://the-talents.nl/sitemap.xml` in bij Google Search Console.

## Aanpassen
Teksten en prijzen staan in `build.py`. Daarna:
- `python3 build.py`      → preview in `site/`
- `python3 build.py prod` → live-versie in `dist/`
Stijl: `site/assets/site.css` + `site/assets/components.css`. Script: `site/assets/site.js`.

## Mappen
- `dist/` – live-versie (document root voor the-talents.nl)
- `site/` – bronbestanden (CSS, JS, afbeeldingen) en een lokale preview (`site/index.html`)
- `build.py` – genereert alle 16 pagina's uit één bron
- `verzenden.php` – formulierverwerking (contact + proefles)

## Git-deploy op Cloud86 (Plesk)
Koppel deze repository in Plesk via Git en zet bij Hosting-instellingen de document root op `httpdocs/dist`.
