# Delfia Putri Yanda — portfolio redesign ("operations board")

A storyboard-inspired redesign of
[delfiaayanda/delfiaayanda-portofolio](https://github.com/delfiaayanda/delfiaayanda-portofolio).
The original repository is the untouched source of truth; this folder is the redesigned production candidate.

Static HTML and CSS with no runtime dependencies. One small script (`assets/js/board.js`) adds the skill filter on the project board; without JavaScript every project still shows.

## Layout

```
build.py                  generator (Python 3 standard library only)
src/pages/*.html          page bodies carried over word for word from the original site
assets/css/board.css      all styles
assets/js/board.js        project-board skill filter
assets/img/               images, screenshots and flow diagrams from the original repo
files/inventory-planning/ downloadable work samples (XLSX, Markdown, M, DAX, theme JSON)
*.html                    built pages; these are what gets deployed
legacy/                   the original build.py and style.css, kept for reference only (not deployed content)
```

`build.py` writes the home page, the project board, capabilities, deliverables and the call-sheet
footer from data at the top of the file. It wraps the other pages around the original bodies in `src/pages/`.
To change wording on About, Experience, Credentials, a case study or the older work samples, edit
the matching file in `src/pages/` and rebuild.

## Build and preview

```powershell
py build.py                                   # or: python build.py / python3 build.py
py -m http.server 8000                        # then open http://localhost:8000
```

Commit the built `*.html` files. The hosts below serve the folder as it is, with no build step.

## Create the GitHub repository

The redesign was prepared without access to your GitHub account. Git and GitHub CLI were not installed on
the machine where it was built. Install Git from https://git-scm.com/download/win, and optionally GitHub CLI
from https://cli.github.com, then:

```powershell
cd C:\Users\User\delfia-portfolio-redesign
git init -b main
git add .
git commit -m "Storyboard-inspired portfolio redesign"

# Option A, GitHub CLI (log in through the browser; never paste a token in chat)
gh auth login
gh repo create delfiaayanda-portfolio-redesign --public --source . --remote origin --push

# Option B, without gh: create an empty public repo named delfiaayanda-portfolio-redesign
# on github.com (no README or licence), then:
git remote add origin https://github.com/delfiaayanda/delfiaayanda-portfolio-redesign.git
git push -u origin main
```

## Deploy (free)

**GitHub Pages:** in the new repo, go to Settings → Pages → Build and deployment → Source: *Deploy from a branch*,
Branch: `main`, folder `/ (root)`. The site appears at
`https://delfiaayanda.github.io/delfiaayanda-portfolio-redesign/` after about a minute. The `.nojekyll` file stops
Jekyll processing. Leave the *Custom domain* field empty, so the original site and its domain or DNS stay as they are.

**Cloudflare Pages (alternative):** Workers & Pages → Create → Pages → Connect to Git → pick the repo.
Framework preset: *None*, build command: empty, output directory: `/`. You get a `*.pages.dev` URL.

## Content rules kept from the original

- Every project is labelled as work tooling (sanitised), demonstration (fictional data), application sample or research.
- No employer data, credentials or internal reports are published.
- Automation work is described as built with AI assistance, as on the original site.
