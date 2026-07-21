Ports and health endpoints
==========================

Ports
-----

======  ============================  =================================
Port    Component                     Notes
======  ============================  =================================
5174    Builder UI server             Default Conduit / stations app
3001    tier34 Sandbox Server         Separate process / repo
11435   Sovereign local inference     OpenAI-compatible ``/v1``
3002    Music UI server (other app)   Not Builder; mentioned for clarity
======  ============================  =================================

Health and readiness
--------------------

* ``GET /health`` — liveness; desktop launcher typically waits on this.
* ``GET /api/health`` — API liveness mirror.
* ``GET /ready`` — readiness (for example data directory writable / DB).

Do not assume ``/health`` success implies every optional worker (TTS, image
forge, Stripe, managed compile) is configured.
