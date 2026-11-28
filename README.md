# Sameena Kausar — Software Engineering Portfolio

Personal full-stack software engineering portfolio hosted on GitHub Pages at [sameena70.github.io](https://sameena70.github.io/). Includes four project case studies, an interactive browser-based Developer Lab, an experience timeline, and technical notes.

## Stack & Architecture

- **Static site generator:** Dependency-free Python 3.10+ script (`scripts/build.py`) rendering content from `src/content.py` and `src/lab.html` into `dist/`.
- **Frontend:** Semantic HTML, custom responsive CSS (`public/assets/styles.css`), and vanilla ES modules (`public/assets/main.js`, `public/assets/lab.js`).
- **Interactive Dev Lab:** Runs browser-side simulations for API authorization rules, relational schemas, and pickup state transitions, alongside compiled TypeScript logic (`public/assets/logic/calculator-logic.js`) and interactive demos.
- **CI/CD:** GitHub Actions (`.github/workflows/pages.yml`) builds `dist/`, runs structural, HTTP, syntax, and Playwright browser checks, and deploys directly to GitHub Pages.

## Project Structure

| Path | Purpose |
|---|---|
| `src/content.py` | Profile details, project case studies, experience, skills, and technical notes |
| `src/lab.html` | Markup for the interactive Developer Lab panels |
| `scripts/build.py` | Static HTML, SVG illustration, sitemap, and asset build script |
| `public/assets/` | Stylesheets, ES modules, and compiled calculator logic |
| `public/og/` | Static Open Graph preview images (`1200×630`) |
| `public/resume/` | Downloadable PDF resume |
| `tests/` | Structural HTML/link checks, HTTP smoke tests, and Playwright regression suite |
| `.github/workflows/pages.yml` | Automated validation and GitHub Pages deployment pipeline |

## Local Development

Python 3.10+ is required to build and serve the site locally. Node.js is optional for syntax checks and npm script aliases.

```bash
# Build the site into dist/
python scripts/build.py

# Serve locally on http://127.0.0.1:8765/
python -m http.server 8765 --bind 127.0.0.1 --directory dist
```

Equivalent npm scripts are defined in `package.json`:

```bash
npm run build
npm run preview
```

## Validation & Tests

```bash
python scripts/build.py
python tests/validate.py
python tests/http_smoke.py
npm run check
```

To run the end-to-end Playwright browser tests locally:

```bash
python -m pip install playwright
python -m playwright install chromium
```

Start the local server (`npm run preview`) in one terminal and run `python tests/browser.py` in another.

## Notes on Scope

- Edit files in `src/` and `public/` rather than `dist/` (`dist/` is generated on build and ignored by Git).
- The Dev Lab calculator and test runner execute compiled logic from the TypeScript project; the API explorer, database explorer, and workflow simulator run locally in the browser with sample data and no live backend.
