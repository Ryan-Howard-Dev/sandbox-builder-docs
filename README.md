# Sandbox Builder docs

Operator documentation for Sandbox Builder (Conduit stations).  
Application source is private; this repo is docs only.

## Read the docs (rendered)

**https://ryan-howard-dev.github.io/sandbox-builder-docs/**

The published site is the Sphinx/GitHub Pages reading experience, with rendered navigation and search. [Documentation workflow run #6](https://github.com/Ryan-Howard-Dev/sandbox-builder-docs/actions/runs/51961114455) completed successfully at source revision [`e8138af`](https://github.com/Ryan-Howard-Dev/sandbox-builder-docs/commit/e8138afea2c8dcc93fa4920fb3962d19c3c934eb), with both the build and deployment jobs successful. [Earlier deployment evidence](https://github.com/Ryan-Howard-Dev/sandbox-builder-docs/actions/runs/51684112927) is retained. This is workflow evidence, not current live-page readback or native application runtime verification.

If the rendered site is unavailable, inspect the [source index](./docs/index.rst) and the source links below. Raw `.rst` files are a source reference, not a replacement for Sphinx-rendered navigation and search.

## Diátaxis map

| Type | Purpose | Rendered page | Source fallback |
|------|---------|---------------|-----------------|
| **Tutorial** | First success | [First success](https://ryan-howard-dev.github.io/sandbox-builder-docs/tutorial/first-success.html) | [Source](./docs/tutorial/first-success.rst) |
| **How-to** | Task guides | [How-to](https://ryan-howard-dev.github.io/sandbox-builder-docs/howto/power-source.html) | [Source](./docs/howto/power-source.rst) |
| **Reference** | Facts to look up | [Ports & health](https://ryan-howard-dev.github.io/sandbox-builder-docs/reference/ports-and-health.html) | [Source](./docs/reference/ports-and-health.rst) |
| **Explanation** | Concepts | [Ecosystem](https://ryan-howard-dev.github.io/sandbox-builder-docs/explanation/ecosystem.html) | [Source](./docs/explanation/ecosystem.rst) |

**Capability map:** [Product status](https://ryan-howard-dev.github.io/sandbox-builder-docs/status.html) · [source](./docs/status.rst). Status provides a documented capability map, not a currently verified product runtime.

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

From the root of this documentation repository, use the virtual environment's
own Python interpreter directly. No shell activation is required.

**Linux/macOS (POSIX shell)**

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -m sphinx -b html docs docs/_build/html
```

**Windows PowerShell**

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m sphinx -b html docs docs/_build/html
```

Open `docs/_build/html/index.html`.

Sources live under `docs/` (`.rst`). CI rebuilds and deploys Pages on every push to `main`.

## License

[CC BY 4.0](LICENSE) — [Ryan Howard](https://github.com/Ryan-Howard-Dev)
