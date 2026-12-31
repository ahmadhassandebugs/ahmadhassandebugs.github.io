# Ahmad Hassan — static portfolio

A lightweight personal website built with Python 3’s standard library. No Ruby, Node, theme, or third-party build dependencies.

## Build and preview

```sh
python3 scripts/build.py
python3 scripts/build_cv_pdf.py   # optional: regenerate assets/pdf/ahmad_hassan_cv.pdf via headless Chrome
python3 -m http.server 8000 --directory dist
```

Open http://localhost:8000. The generated `dist/` folder is the deployable site.

## Content

- Introduction & Focus areas: `scripts/build.py` (homepage sections).
- News: `_news/*.md`; May 2026 ByteDance announcement is included by the builder.
- Blog: add dated Markdown files to `_posts/` with title and description front matter; the builder supports paragraphs, headings, links, bold text, lists, and existing HTML.
- Selected publications: entries marked `selected={true}` in `_bibliography/papers.bib`.
- CV: edit `_data/cv.json` (single source of truth for both the `/cv/` webpage and the downloadable PDF); run `python3 scripts/build_cv_pdf.py` to regenerate `assets/pdf/ahmad_hassan_cv.pdf` using headless Chrome (no LaTeX or Overleaf required).
- Styling: `style.css`.

Retired al-folio templates and tooling were removed; earlier versions remain in Git history. The deployment workflow builds `dist/` and publishes to the existing `gh-pages` branch on pushes to `main` or `master`. Pull requests build without deploying. Existing GitHub Pages branch settings are retained.

Stylesheets use content-hashed filenames, so each style update receives a fresh browser cache entry. Personal research assets and their existing URLs are retained.
