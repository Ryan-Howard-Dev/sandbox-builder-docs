Choose a power source for compile and chat
==========================================

Sandbox Builder routes generation through a **power source** preference.
Pick the lane that matches your constraints (keys, desktop, hosted entitlement).

Power sources
-------------

===========  ===========================================================
Value        Meaning
===========  ===========================================================
BYOK         Bring your own API key (provider + key in settings)
WEBGPU       Product label: **Sovereign / local gateway** (bundled or Labs)
P2P          Preview / experiment — generation is **not** allowed
SANDBOX_HOSTED  Server-managed compile (Clerk + entitlement required)
===========  ===========================================================

.. note::

   The stored id ``WEBGPU`` is historical. On desktop, the primary local path is
   the bundled OpenAI-compatible gateway (default ``127.0.0.1:11435``), not
   browser WebGPU. Optional in-browser WebLLM remains behind a Labs flag.

BYOK (cloud or compatible endpoint)
-----------------------------------

1. Open **Settings → power / provider**.
2. Set power source to **BYOK**.
3. Choose provider (for example Google / OpenAI-compatible) and model.
4. Enter your API key (stored in browser settings; server may also use a vault).
5. Compile from **Sand** or chat from a station co-pilot.

Sovereign / local (desktop)
---------------------------

1. Complete :doc:`sovereign-local`.
2. Set power source to **Sovereign / WebGPU** (``WEBGPU``).
3. Confirm the local gateway is reachable before compiling.

Sandbox Hosted
--------------

1. Enable Clerk auth for the deployment.
2. Ensure the operator configured hosted compile keys on the server.
3. Sign in with an entitled account.
4. Set power source to **Sandbox Hosted**.

P2P
---

Do not expect compile or chat to succeed. The product **blocks** generation for
this power source by design.
