Harbor production checklist
===========================

Operator checklist for a production-like Builder host. Adjust names to your
private deployment scripts.

Pre-flight
----------

* Run the Harbor dry-run against your base URL (local mock or production env).
* In production mode, missing required secrets should **fail** the audit.

Required secrets (typical)
--------------------------

* ``VAULT_MASTER_KEY`` — vault encryption (generate with a CSPRNG; never commit)
* ``PREVIEW_SECRET`` — must not remain a documented development default
* ``PUBLIC_URL`` — public origin, no trailing slash
* Clerk keys when ``AUTH_REQUIRED=true``
* Stripe keys when billing is enabled

Boot behaviour (production)
---------------------------

When ``NODE_ENV=production`` (desktop mode may skip some checks), the server
should refuse to start if vault/preview/auth requirements are not met.
Billing and managed compile may be soft blockers (process up, feature 503).

Health probes after deploy
--------------------------

===============================  =========================
Endpoint                         Expectation
===============================  =========================
``GET /health``                  ``{ ok: true }``
``GET /api/health``              ``{ ok: true }``
``GET /ready``                   data dir / DB checks
``GET /api/billing/status``      plan + Stripe configured
``GET /api/sand/managed-compile/health``  blockers list
===============================  =========================

CI note
-------

End-to-end CI commonly runs with generate/chat/billing **mocks**. Treat mock
green as regression signal, not proof of live provider wiring.
