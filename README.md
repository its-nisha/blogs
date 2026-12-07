# Blogs

## Preview locally

```bash
pip install -r requirements.txt      # jupyter, matplotlib, numpy
quarto preview                       # live-reloading preview at http://localhost:xxxx
```
## Publish to GitHub Pages

1. Create a GitHub repository and push this folder to its `main` branch.
2. Create the `gh-pages` branch once, either by running `quarto publish gh-pages` locally (it builds the site and pushes it), or manually:
   ```bash
   git checkout --orphan gh-pages && git rm -rf . && git commit --allow-empty -m "init" \
     && git push origin gh-pages && git checkout main
   ```
3. In the repository, go to **Settings → Pages** and set the source to **Deploy from a branch → `gh-pages` / root**.
4. From now on, every push to `main` triggers `.github/workflows/publish.yml`, which renders the site and publishes it.

## How the project is organised

```
_quarto.yml               site, theme (flatly / darkly), HTML options
index.qmd                 landing page that lists the posts
posts/_metadata.yml       settings shared by all posts
posts/index.qmd
shared/figstyle.py        colours and matplotlib defaults for all figures
assets/                   theme-light.scss, theme-dark.scss, common.scss
references.bib            bibliography
scripts/make_thumbnails.py   regenerates the social-preview images
.github/workflows/publish.yml   CI: render + publish on push to main
```

## Good to know

- **`_freeze/` should be committed.** With `freeze: auto`, Quarto re-runs a post's Python cells only when that post changes, and stores the results in `_freeze/`. Committing it makes CI builds faster and more stable.
- **Dark-mode figures.** Figures are drawn on a white background. In dark mode, `assets/common.scss` applies a CSS filter (`invert` + `hue-rotate`) to figure images, which keeps the hues and flips the lightness. This suits simple diagrams. If you add photos or screenshots, give them a container that does not match `div[id^="fig-"]`, or delete that block.
- **Cross-references work within a post only.** `@fig-...`, `@eq-...`, `@sec-...` and `@tbl-...` cannot point into the other post, so cross-post references are ordinary links such as `[Part 2](../attention-geometry-2/index.qmd#sec-caveats)`.
- **Post order on the home page** comes from `sort: "title"` in `index.qmd`. Keep "Part 1" and "Part 2" in the titles, or change the sort.
- **Social previews** use each post's `thumbnail.png` (1200 × 630). Re-run `python scripts/make_thumbnails.py` after changing it.

