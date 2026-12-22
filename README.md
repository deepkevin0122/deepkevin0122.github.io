# deepkevin0122.github.io

Personal academic homepage and bilingual (EN/ZH) technical blog of **Xiaorui Zhao (赵肖睿 / Deep_Kevin)**, built with **Astro 5**, self-hosted **KaTeX**, and **Shiki** syntax highlighting, deployed automatically via GitHub Actions to [https://deepkevin0122.github.io](https://deepkevin0122.github.io).

## Structure

- `src/data/site.ts` — Edit your bio, affiliation, Scholar/CV links, research thrusts, and accepted publications here.
- `src/content/blog/` — Markdown posts (includes 96 migrated CSDN Markdown articles from 2020–2026). To publish a new post, just drop a new `.md` file here!
- `src/data/csdn_legacy_archive.json` — Searchable index of 468 legacy rich-text CSDN articles (2018–2020).
- `public/images/csdn/` — Localized, watermark-free images from migrated posts.
- `public/projects/` — Drop standalone static paper project pages here (`public/projects/<slug>/index.html` -> `/projects/<slug>/`).
- `src/pages/privacy.astro` — Bilingual privacy policy served at `/privacy/`.

## Local Development

```bash
npm install
npm run dev       # http://localhost:4321
npm run build     # static output in ./dist
```
