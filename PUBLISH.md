# Publish / maintain

## Live site

https://ryan-howard-dev.github.io/sandbox-builder-docs/

Pushes to `main` run `.github/workflows/deploy-docs.yml` (Sphinx → GitHub Pages).

## First-time Pages enable (if the workflow fails on permissions)

```powershell
$gh = "C:\Program Files\GitHub CLI\gh.exe"
& $gh api -X POST repos/Ryan-Howard-Dev/sandbox-builder-docs/pages -f build_type=workflow -f source[branch]=main -f source[path]=/
```

Or: repo **Settings → Pages → Build and deployment → Source: GitHub Actions**.

## Local build

```bash
pip install -r requirements.txt
sphinx-build -b html docs docs/_build/html
```
