# Publish this portfolio to GitHub

The Sandbox Builder **product** stays private. Publish **only** this docs folder as its own repository.

## One-time setup

```bash
cd /path/to/sandbox-builder-docs
git init
git add .
git commit -m "Initial Sandbox Builder documentation portfolio (Diátaxis + Sphinx)"
gh repo create sandbox-builder-docs --public --source=. --remote=origin --push
```

Or create an empty public repo `Ryan-Howard-Dev/sandbox-builder-docs` on GitHub, then:

```bash
git remote add origin https://github.com/Ryan-Howard-Dev/sandbox-builder-docs.git
git branch -M main
git push -u origin main
```

## Profile touch-ups

1. GitHub profile bio example:  
   `Technical Author · Diátaxis · Git / Linux / docs-as-code · SSRD`
2. Pin **sandbox-builder-docs** (and optionally a docs-led Music Console repo).
3. Keep product repos **private**.

## Do not publish from the product tree

Do not `git push` the full Conduit/Builder application source if your goal is IP protection. This directory is the public surface.
