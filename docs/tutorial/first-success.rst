First success (local UI)
========================

.. note::

   Read this page on the `rendered docs site
   <https://ryan-howard-dev.github.io/sandbox-builder-docs/tutorial/first-success.html>`_
   (GitHub Pages). Sphinx roles such as ``:doc:`` do not resolve in GitHub's
   raw ``.rst`` file view.

This tutorial gets you to a running Sandbox Builder UI and a confirmed health
check. It does **not** require tier34, desktop packaging, or a cloud API key.

Prerequisites
-------------

* Linux, macOS, or Windows
* Node.js 20+ and npm
* Access to the **private** Sandbox Builder application repository (not this docs repo)

Steps
-----

1. Clone and install the application (private repo)::

     npm install

2. Initialise the environment file only if it does not already exist.
   Preserve any existing configuration, including local keys and settings.

   Linux or macOS (POSIX shell)::

     if [ ! -e .env ] && [ ! -L .env ]; then
         cp -n .env.example .env
     fi

   Windows PowerShell::

     if (-not (Test-Path -LiteralPath '.env')) {
         [System.IO.File]::Copy(
             (Join-Path $PWD '.env.example'),
             (Join-Path $PWD '.env'),
             $false)
     }

   Do not overwrite an existing file to retry setup. If copying fails, stop
   and resolve the problem before continuing. For a first learning run, keep
   AUTH_REQUIRED unset/false unless you already use Clerk. Preserve the
   intended authentication configuration for any existing deployment.

3. Start the UI server::

     npm run dev

4. Open the app::

     http://127.0.0.1:5174/

5. Confirm liveness in another terminal.

   Linux or macOS (POSIX shell)::

     curl -s http://127.0.0.1:5174/health

   Windows PowerShell (when the Windows curl executable is available)::

     curl.exe -s http://127.0.0.1:5174/health

   Windows PowerShell 5.1 aliases ``curl`` to a different command. Use the
   explicit executable name above; no alias or shell configuration change is needed.
   See the `Microsoft curl on Windows documentation <https://learn.microsoft.com/windows/curl/>`_.

   You should see JSON with ``ok: true``.

What you achieved
-----------------

* The **UI server** is running on port **5174**.
* You verified the process with ``GET /health``.

What you did **not** do yet
---------------------------

* Connect Sandbox Server (tier34) on port **3001** — optional; see :doc:`/howto/connect-tier34`.
* Enable sovereign local inference — desktop path; see :doc:`/howto/sovereign-local`.
* Deploy Harbor production — see :doc:`/howto/harbor-checklist`.

Next
----

* Prefer offline demos: open **Sand** and use a golden-path / offline template compile (no API key).
* Prefer your own model key: :doc:`/howto/power-source`.
