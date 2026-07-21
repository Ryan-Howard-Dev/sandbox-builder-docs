Environment variables (operator reference)
==========================================

This is a **documentation portfolio** reference. Exact names live in the
private application's ``.env.example``. Never commit live secrets.

Common categories
-----------------

Authentication
~~~~~~~~~~~~~~

* Clerk secret / publishable keys when auth is required
* ``AUTH_REQUIRED`` — production should default to requiring auth

Secrets and previews
~~~~~~~~~~~~~~~~~~~~

* ``VAULT_MASTER_KEY`` — encrypts stored provider keys
* ``PREVIEW_SECRET`` — signs preview URLs; reject known dev defaults in prod
* ``PUBLIC_URL`` — canonical public origin

Billing
~~~~~~~

* Stripe secret, price id, webhook secret

Sovereign / local
~~~~~~~~~~~~~~~~~

* ``LLAMA_CPP_RELEASE_TAG`` — pin sidecar download
* ``SOVEREIGN_INFERENCE_PORT`` — override probe port (default 11435)

Harbor / staging probes
~~~~~~~~~~~~~~~~~~~~~~~

* ``HARBOR_BASE_URL`` — target for dry-run / staging smoke scripts

E2E mocks
~~~~~~~~~

* Flags such as ``E2E_MOCK_GENERATE``, ``E2E_MOCK_CHAT``, ``E2E_MOCK_BILLING``
  enable CI without live providers.
