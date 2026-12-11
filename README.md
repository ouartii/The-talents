# Zwemschool The Talents – website (the-talents.nl)

Website van Zwemschool The Talents, gebouwd met **Astro + TypeScript**. Elke pagina wordt bij het bouwen omgezet naar statische HTML (snel en goed vindbaar in Google). De URL's zijn gelijk aan de oude WordPress-site (`/tarieven/`, `/rooster/` enz.).

## Snel starten

```bash
npm install
npm run dev      # lokale ontwikkelserver op http://localhost:4321
npm run build    # typecheck (astro check) + productiebuild naar dist/
npm run preview  # bekijk de build lokaal
```

Vereist Node.js 22.23.4 of hoger (Node 24 aanbevolen).

## Projectstructuur

```
src/
  data/site.ts        contactgegevens, menu, prijzen, rooster, reviews, FAQ, werkwijze
  data/legal.ts       algemene voorwaarden en privacyverklaring
  data/icons.ts       iconen
  components/         Header, Footer, PageHero, PriceCard, Reviews, Faq, ContactForm, Embed, Cta, ...
  layouts/Base.astro  <head>, SEO-meta, JSON-LD, header en footer
  pages/              één bestand per pagina (16 pagina's) + sitemap.xml.ts
  scripts/site.ts     menu, animaties, carrousel, formulieren (TypeScript)
  styles/global.css   volledige huisstijl
public/
  img/, downloads/    afbeeldingen en de voorwaarden (.docx)
  verzenden.php       formulierverwerking (alleen op hosting met PHP)
  .htaccess, robots.txt
```

Teksten en prijzen aanpassen: meestal in `src/data/site.ts`, anders in het betreffende bestand in `src/pages/`.

## Deployen

**Hostinger (Web App, Git-import)** – kies de branch `main`, framework Astro (of "Other"):
- Build command: `npm run build`
- Output directory: `dist`
- Node.js-versie: 24.x

**Cloud86 / Plesk** – voer `npm run build` uit en upload de inhoud van `dist/` naar `httpdocs/` (inclusief `.htaccess`).

## Embeds en formulieren
- Rooster: Google Agenda (iframe). Contact: Google Maps (iframe).
- Inschrijven: We-Score inschrijfformulier (script). Werkt alleen op het domein the-talents.nl.
- Contact- en proeflesformulier posten naar `/verzenden.php` (PHP `mail()` naar info@the-talents.nl). Zonder PHP krijgt de bezoeker een melding om te mailen of te bellen.
