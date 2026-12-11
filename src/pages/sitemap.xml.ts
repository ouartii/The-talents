import type { APIRoute } from 'astro';
import { ROUTES, SITE } from '@/data/site';

/** Genereert /sitemap.xml met alle pagina's uit ROUTES. */
export const GET: APIRoute = () => {
  const urls = Object.values(ROUTES)
    .map((path) => `  <url><loc>${SITE.domain}${path}</loc></url>`)
    .join('\n');
  const xml = `<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n${urls}\n</urlset>\n`;
  return new Response(xml, { headers: { 'Content-Type': 'application/xml; charset=utf-8' } });
};
