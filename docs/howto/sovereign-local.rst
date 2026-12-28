Enable sovereign local inference (desktop)
==========================================

Use this when you want compile/chat against a **local** OpenAI-compatible
endpoint without installing Ollama or LM Studio yourself.

Prerequisites
-------------

* Access to the **private** Sandbox Builder application repository, with
  dependencies installed in its local checkout (see :doc:`/tutorial/first-success`).
* The application's Tauri desktop build prerequisites for your platform
* Ability to fetch the llama.cpp ``llama-server`` sidecar for your platform
* Disk space for a GGUF model

Procedure
---------

Run the terminal commands from the root of the private application checkout,
not from this public documentation repository. The public repository contains
neither the application ``package.json`` nor the sidecar scripts. The commands
below document the private application workflow; their availability depends on
your application checkout.

1. Fetch the inference sidecar (example for maintained Windows x64 packaging)::

     node scripts/fetch-llama-server.mjs
     npm run build:desktop

2. In the app: **Settings → Sovereign local → Download model**  
   Default learning mirror is a small instruct GGUF (configurable URL).

3. Start the engine. It listens on::

     http://127.0.0.1:11435/v1

4. Set power source to **Sovereign / WebGPU** so compile and chat prefer the
   bundled gateway settings.

5. Optional smoke probe::

     node scripts/sovereign-local-smoke.mjs

Browser without desktop
-----------------------

* **Offline compile templates** (todo, kanban, landing, and similar) work with
  zero AI.
* Labs WebLLM is optional and only when Labs is enabled.

Troubleshooting
---------------

* If compile fails immediately on the sovereign power source, confirm
  ``11435`` answers ``/v1/models`` before blaming the UI.
* Packaging must include the inference binary and allow the desktop shell to
  spawn it; an empty binaries directory means the engine cannot start.
