// @ts-check
import { defineConfig } from 'astro/config';

// Zwemschool The Talents – statische site, zelfde URL-structuur als de oude WordPress-site (/tarieven/ enz.)
export default defineConfig({
  site: 'https://the-talents.nl',
  trailingSlash: 'always',
  build: { format: 'directory' },
  compressHTML: true,
});
