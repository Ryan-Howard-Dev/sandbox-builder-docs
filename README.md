# Sandbox Builder docs

Operator documentation for Sandbox Builder (Conduit stations).  
Application source is private; this repo is docs only.

## Read the docs (rendered)

**https://ryan-howard-dev.github.io/sandbox-builder-docs/**

That site is the Sphinx build (GitHub Pages). Cross-links, toctree, and search work there.  
Do not treat raw `.rst` files on GitHub as the reading experience — reStructuredText roles like `:doc:` only resolve after Sphinx builds.

## Diátaxis map

| Type | Purpose | Start here |
|------|---------|------------|
| **Tutorial** | First success | [First success](https://ryan-howard-dev.github.io/sandbox-builder-docs/tutorial/first-success.html) |
| **How-to** | Task guides | [How-to](https://ryan-howard-dev.github.io/sandbox-builder-docs/howto/power-source.html) |
| **Reference** | Facts to look up | [Ports & health](https://ryan-howard-dev.github.io/sandbox-builder-docs/reference/ports-and-health.html) |
| **Explanation** | Concepts | [Ecosystem](https://ryan-howard-dev.github.io/sandbox-builder-docs/explanation/ecosystem.html) |

**Capability map:** [Product status](https://ryan-howard-dev.github.io/sandbox-builder-docs/status.html)

## What Sandbox Builder is

A multi-station toolchain (Ocean → Sandstone → Sand → Reef → Shore) with:

- Local UI server on **`:5174`**
- Optional desktop shell (Tauri + local sidecar)
- BYOK / gateway / hosted power sources for compile & chat
- Optional link to **tier34** (Sandbox Server on **`:3001`**) — separate product

### How the documented Builder workflow fits together

![Sandbox Builder: local UI and ready offline Sand template compilation, with optional beta provider, desktop, tier34 and preview/packaging paths. WASM remains a stub and P2P generation is blocked.](./docs/assets/sandbox-builder-workflow.svg)

*Scope:* Public operator documentation describes these capability statuses; the application implementation remains private. This is not a current runtime test or verified production output. [First local UI run](https://ryan-howard-dev.github.io/sandbox-builder-docs/tutorial/first-success.html) · [Ecosystem](https://ryan-howard-dev.github.io/sandbox-builder-docs/explanation/ecosystem.html) · [Product status](https://ryan-howard-dev.github.io/sandbox-builder-docs/status.html) · [Ports and health](https://ryan-howard-dev.github.io/sandbox-builder-docs/reference/ports-and-health.html).

## Build locally (Sphinx + reStructuredText)

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# Linux/macOS: source .venv/bin/activate
pip install -r requirements.txt
sphinx-build -b html docs docs/_build/html
```

Open `docs/_build/html/index.html`.

Sources live under `docs/` (`.rst`). CI rebuilds and deploys Pages on every push to `main`.

## License

[CC BY 4.0](LICENSE) — [Ryan Howard](https://github.com/Ryan-Howard-Dev)
