# jakeoung.github.io

A lightweight personal website for GitHub Pages. Plain HTML and CSS; no dependency installation or build step is required.

## Development

Use the existing checkout; each cloud task already has an isolated workspace. Do not create a worktree unless explicitly requested.

```sh
cd /workspace/jakeoung.github.io
python3 -m http.server 3000 --bind 0.0.0.0
```

From a second terminal, check `curl -fsS http://127.0.0.1:3000/` and inspect the page at desktop and mobile widths. Port 3000 must be free before starting. Do not stop unrelated services.

## Content

`index.html` contains the homepage; the other root HTML files contain the remaining sections, `assets/style.css` contains the responsive theme, and `assets/favicon.svg` contains the icon. No external fonts, scripts, or tracking are needed.

The Home, Director, Members, Publications, Research, and Lecture & notes pages were migrated from https://sites.google.com/view/jakeoung. English and Korean text, citations, code links, and lecture slide links are retained. Small display artifacts and empty layout blocks were removed. External links remain external; access to their content may require the original provider's permissions.

The layout follows the original Google Sites structure: white background, compact sections, an unboxed publication list, and the original method/domain highlight colors.

Original portraits and research figures are not yet bundled. Fresh Google Sites image URLs redirect to `lh7-rt.googleusercontent.com`, which is currently blocked by the cloud environment network policy. Older image tokens also returned Google HTTP 403. The additional image hostname has been saved in the environment network draft. After it is allowed, retrieve fresh source pages, download the original assets into `assets/`, and restore them in their original sections. Do not publish expiring Google image URLs as permanent image sources. The original site remains linked from every page.

## Deployment

In GitHub repository **Settings → Pages → Build and deployment → Source**, select **GitHub Actions**. Once the site is committed and pushed to `main`, `.github/workflows/pages.yml` deploys only the public HTML and assets. Manual runs are also supported. Deployment requires repository write access and Pages to be enabled. A successful push does not by itself confirm that Pages deployment succeeded; check the Actions run.
