# James Kennon Rice

This repository contains the Quarto source for [jameskrice7.github.io](https://jameskrice7.github.io/).

## Work on the site

Install Quarto 1.10.18 and Python 3.12 to match GitHub Actions. From the repository root, run:

```sh
quarto preview site
```

Edit pages and assets under `site/`. The home page is `site/index.qmd`, navigation is in `site/_quarto.yml`, and teaching downloads are in `site/files/teaching/`.

## Build and deploy

```sh
quarto render site
python migration/verify.py
```

Pull requests run the render and verification steps and upload a preview artifact. Pushes to `master` deploy the rendered output from `site/_site` to GitHub Pages using GitHub Actions.

The verification script checks published URLs, assets, internal links, and teaching downloads. The migration data also supports the published Atom feed. The old Academic Pages sources are available in Git history, and unpublished drafts are kept in `_drafts/`.
