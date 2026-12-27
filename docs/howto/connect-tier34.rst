Connect tier34 (Sandbox Server)
===============================

tier34 is the **Sandbox Server** process (default port **3001**) for Feed,
acquire, locker sync, and Connect. It is **not** the Builder UI server.

Procedure
---------

1. From the Music / Sandbox Server project (companion repo), reuse the
   existing tier34 service if its identity is known and it is healthy. If no
   service is running, confirm port 3001 is unused before starting it::

     npm run start:tier34

   The companion project's ``dev:tier34`` script terminates the listener on
   port 3001 before starting. Do not use it for this connection tutorial.
   If the port is in use by an unrelated or unidentified process, stop here
   and establish ownership rather than interrupting it.

2. In Builder: **Settings → Ecosystem & tier34**.

3. Set Server URL to::

     http://127.0.0.1:3001

4. Click **Re-check health** (probes ``GET {url}/health``).

Important distinctions
----------------------

* **Connection mode** (off / remote / anchor) is a preference. It does **not**
  by itself set the API URL.
* **Server URL** is what clients call.
* Anchor Start/Stop for spawning tier34 from Builder remains limited; run
  tier34 manually today.
* The desktop **UI sidecar** embeds the Builder UI server on **5174** — not
  tier34.

Honesty (Builder v1)
--------------------

=============  ==========================================
Feature        Status
=============  ==========================================
Health probe   Wired
Feed in UI     Not wired — use Music console / tier34 API
Locker sync    Not wired — health OK only
Spawn tier34   Not available from Builder alone
=============  ==========================================
