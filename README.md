# Sandbox Builder — Documentation Portfolio

**Public documentation** for Sandbox Builder (Conduit stations).  
The product source code is **private**. This repository is the documentation portfolio.

Built for readers who care about **accuracy, structure, and Diátaxis** — the same bar open-source documentation teams expect.

## Diátaxis map

| Type | Purpose | Start here |
|------|---------|------------|
| **Tutorial** | Learning-oriented — first success | [First success](docs/tutorial/first-success.rst) |
| **How-to** | Task-oriented — goals you already have | [How-to guides](docs/howto/) |
| **Reference** | Information-oriented — facts to look up | [Reference](docs/reference/) |
| **Explanation** | Understanding-oriented — concepts & tradeoffs | [Explanation](docs/explanation/) |

**Honest capability map:** [Product status](docs/status.rst)

## What Sandbox Builder is

A multi-station creative toolchain (Ocean → Sandstone → Sand → Reef → Shore) with:

- Local UI server on **`:5174`**
- Optional desktop shell (Tauri + local sidecar)
- BYOK / gateway / hosted power sources for compile & chat
- Optional link to **tier34** (Sandbox Server on **`:3001`**) — separate product

It is **not** Sandbox Server (tier34). Naming is documented in [Explanation: Ecosystem](docs/explanation/ecosystem.rst).

## Build these docs (Sphinx + reStructuredText)

```bash
cd sandbox-builder-docs
python -m venv .venv
# Windows:
.venv\Scripts\activate
# Linux/macOS:
# source .venv/bin/activate

pip install -r requirements.txt
cd docs
sphinx-build -b html . _build/html
```

Open ``docs/_build/html/index.html`` in a browser.

## Publish

See [PUBLISH.md](PUBLISH.md) to push this folder as ``Ryan-Howard-Dev/sandbox-builder-docs``.

## Author

[Ryan Howard](https://github.com/Ryan-Howard-Dev) — documentation-led portfolio for open-source documentation practice.

## License

Documentation is licensed under [CC BY 4.0](LICENSE).
