Product status (honest capability map)
======================================

Status vocabulary: **ready** (usable for the stated path), **beta**
(works with gaps), **stub** (endpoint or UI exists; behaviour incomplete),
**blocked** (explicitly denied).

===========================  ========  ========================================
Capability                   Status    Notes
===========================  ========  ========================================
Local UI on :5174            ready     Primary learning and station path
Offline compile templates    ready     No AI required
BYOK compile / chat          beta      Depends on provider keys and routing
Sovereign local (:11435)     beta      Requires desktop packaging + model
Sandbox Hosted compile       beta      Clerk + server keys + entitlement
P2P generation               blocked   Product denies generate for P2P
WASM compile station         stub      Status API reports stub
tier34 health probe          beta      Wired; Feed/locker sync not in Builder
Harbor dry-run / compose     beta      Operator packaging evolving
Deploy preview API           beta      Application preview, not host sprawl
Golden-path UI guidance      beta      Client progress; not a workflow engine
===========================  ========  ========================================

Documentation commitment
------------------------

When a capability moves, update this page in the same change as the code
(in the private product) and mirror the user-visible truth here.
