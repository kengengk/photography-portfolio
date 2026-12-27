# Photography Portfolio Website

Version 2.0 — a responsive photography portfolio built with HTML, CSS, and JavaScript.

## Pages

- `index.html` — home page and selected work preview
- `portfolio/index.html` — portfolio cover
- `portfolio/portfolio-01.html` through `portfolio/portfolio-04.html` — individual projects
- `about/index.html` — photographer bio
- `contact/index.html` — contact information and social links

## CI/CD and VS Code

GitHub Actions checks local links and assets on pull requests and deploys the static site to GitHub Pages after changes reach `master`. You can also start a deployment manually from the Actions tab with **Website CI/CD**.

Open the repository in VS Code and install the recommended GitHub Actions extension when prompted. The workflow is in `.github/workflows/pages.yml`; its local link checker is `scripts/check_links.py`.

Shared styles and navigation behavior live in `style.css` and `script.js`. Portfolio images live in `assets/portfolio/`.
