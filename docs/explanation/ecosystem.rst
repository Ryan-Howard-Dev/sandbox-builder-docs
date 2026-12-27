Ecosystem: Builder, UI server, and tier34
=========================================

Problem this page solves
------------------------

Teams confuse three different things that share the word “Sandbox”:

1. **Sandbox Builder / Conduit** — stations UI + compile (this product)
2. **UI server** — the HTTP process that serves that UI and its APIs
3. **Sandbox Server (tier34)** — acquire, locker, Feed, Connect (companion)

Naming map
----------

================  ==============================================  =====
Piece             What it is                                      Port
================  ==============================================  =====
Sandbox Server    tier34 — locker, Feed, Connect, acquire         3001
UI server         Builder app shell + station APIs                5174
Sandbox Builder   Stations product (WASM runner still scaffold)   —
Sandbox OS        Broader client layers — not a separate binary   —
================  ==============================================  =====

Desktop shape
-------------

* **Tauri shell** — window, identity, discovery helpers
* **UI sidecar** — bundles the UI server on ``127.0.0.1:5174``
* **tier34** — separate process; configure URL in Settings
* **Sovereign inference** — optional local ``llama-server`` on ``11435``

Why the distinction matters for documentation
---------------------------------------------

If a how-to says “start Sandbox Server” but the reader starts only the UI
server, Feed and locker features will appear “broken” while ``/health`` on
5174 still looks fine. Document **which process** and **which port** every
time.
