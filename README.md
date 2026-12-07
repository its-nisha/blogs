# Nisha's Blog

Explainers on how large language models work and how to evaluate them.

**Live site:** https://its-nisha.github.io/blogs/

The first series, *Self-Attention Explained Geometrically*, is a two-part introduction
to transformer attention for beginners. 

Built with [Quarto](https://quarto.org) and Python, hosted on GitHub Pages.

## Preview locally

Requires [Quarto](https://quarto.org/docs/get-started/) 1.3 or newer and [uv](https://docs.astral.sh/uv/).

```bash
uv sync                      # create .venv and install dependencies
uv run quarto preview        # live-reloading preview
uv run quarto render         # full build into _site/ (run this before committing)
```

## Publish to GitHub Pages

```bash
git add .
git commit -m "Describe the change"
git push
uv run quarto publish gh-pages
```

The site is served from the `gh-pages` branch (**Settings → Pages**).

<!-- For automatic publishing instead: set Settings → Actions → General → Workflow
     permissions to "Read and write", keep requirements.txt current with
     `uv export --no-hashes --no-emit-project -o requirements.txt`, and every push
     to main will publish via .github/workflows/publish.yml. -->

## How the project is organised

```
_quarto.yml                      site settings, theme (flatly / darkly), HTML options
index.qmd                        home page that lists the posts
about.qmd, research.qmd          About and Research pages
posts/_metadata.yml              settings shared by all posts
posts/attention-geometry-1/      Part 1 (index.qmd and thumbnail.png)
posts/attention-geometry-2/      Part 2 (index.qmd and thumbnail.png)
shared/figstyle.py               colours and matplotlib defaults for all figures
assets/                          theme-light.scss, theme-dark.scss, common.scss, photo.jpg
references.bib                   bibliography
scripts/make_thumbnails.py       regenerates the social-preview images
pyproject.toml, uv.lock          Python dependencies (uv)
requirements.txt                 same dependencies, for the optional CI workflow
```

## Notes for maintainers

- **Commit `_freeze/`.** With `freeze: auto`, Quarto re-runs a post's Python cells only when
  that post changes and stores the results in `_freeze/`.
- **Numbers are checked at build time.** Hidden cells in Part 1 assert that the values quoted
  in the text match the code. If you edit the toy vectors, the build fails until the text is updated.
- **Dark-mode figures.** Figures are drawn on a white background. In dark mode,
  `assets/common.scss` applies a CSS filter (`invert` and `hue-rotate`) to figure images.
  This suits simple diagrams. For photos or screenshots, use a container that does not
  match `div[id^="fig-"]`, or delete that block.
- **Cross-references work within a post only.** `@fig-...`, `@eq-...`, `@sec-...` and
  `@tbl-...` cannot point into the other post. Use ordinary links such as
  `[Part 2](../attention-geometry-2/index.qmd#sec-caveats)`.
- **Post order on the home page** comes from `sort: "date desc"` in `index.qmd`, so give
  Part 2 a later date than Part 1.
- **Social previews** use each post's `thumbnail.png` (1200 × 630). Re-run
  `uv run python scripts/make_thumbnails.py` after changing it.
- **README is not rendered.** `README.md` is excluded in `_quarto.yml` so it does not
  appear as a page on the site.