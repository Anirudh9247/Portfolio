import { defineConfig } from 'astro/config';

export default defineConfig({
  output: 'static',
  // Set `site` once the production domain is confirmed in Phase 8.
  // site: 'https://your-domain.com',
  compressHTML: true,
  build: {
    format: 'directory',
    inlineStylesheets: 'always',
  },
  scopedStyleStrategy: 'where',
});
