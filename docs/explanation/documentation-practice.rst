Documentation practice sample
=============================

This page shows how documentation work can sit beside engineering without
publishing private source.

Principles used on Sandbox Builder
----------------------------------

1. **Diátaxis separation** — tutorials do not hide reference tables; status
   pages do not pretend to be tutorials.
2. **Honest capability language** — stub, beta, and blocked states are named
   in the user docs, not only in issue trackers.
3. **Evidence discipline for internal audits** — when reviewing architecture,
   claims are tied to files/symbols and confidence (High / Medium / Low /
   Unknown). That material stays internal unless scrubbed for portfolio use.
4. **Docs-as-code** — Sphinx + reStructuredText, reviewed in Git, built in CI
   when the public docs repo is published.

What is intentionally *not* in this public repo
-----------------------------------------------

* Application source
* Live secrets and tenant data
* Unredacted internal audit dumps

Portfolio intent
----------------

This repository demonstrates **Technical Author** skills: structure, clarity,
operator empathy, and willingness to say what does not work yet.
