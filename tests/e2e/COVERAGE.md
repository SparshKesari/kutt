# End-to-End Test Coverage

> Functional/scenario coverage of the live app surface — not source-line coverage.

**Mode:** gap-fill — adding the missing cases

## Summary

- Existing tests in repo: **5**
- Candidate scenarios: **10** → kept after filtering: **9** (dropped 1)
- Verified live & committed: **1** · discarded 2 · failed 6
- Verify rate: **11.1%**

## Functional surface coverage

- Discovered interactive elements: **0**
- Exercised by a verified test: **0** (**0.0%**)

## Coverage by feature

| Feature | Proposed | Verified |
|---|---|---|
| settings | 2 | 0 |
| signup | 1 | 0 |
| banned | 1 | 1 |
| terms | 1 | 0 |
| reset-password | 1 | 0 |
| shorten | 1 | 0 |
| create-admin | 1 | 0 |
| protected-link | 1 | 0 |
| not-found-page | 1 | 0 |

## Coverage by criticality

| Criticality | Proposed | Verified |
|---|---|---|
| HIGH | 6 | 0 |
| MEDIUM | 4 | 1 |
| LOW | 0 | 0 |

## Coverage by scenario type

| Type | Proposed | Verified |
|---|---|---|
| HAPPY | 5 | 1 |
| NEGATIVE | 3 | 0 |
| EDGE | 2 | 0 |

**Coverage gaps (no scenario of this type yet):**
- banned: missing NEGATIVE, EDGE
- create-admin: missing EDGE
- not-found-page: missing NEGATIVE
- protected-link: missing NEGATIVE, EDGE
- reset-password: missing NEGATIVE, EDGE
- settings: missing EDGE
- shorten: missing NEGATIVE
- signup: missing EDGE
- terms: missing NEGATIVE, EDGE

## Scenarios not verified (not committed as tests)

These flows were proposed but could not be turned into a trustworthy test — surfaced here for visibility, not silently dropped.

| Scenario | Status | Why |
|---|---|---|
| SC-001 · Signup with an already-taken email shows error | failed | behavior not verified — the flow did not complete on the live app after 2 attempt(s) |
| SC-002 · Unauthenticated access to /settings redirects to logout | failed | behavior not verified — the flow did not complete on the live app after 2 attempt(s) |
| SC-003 · Accessing /settings while authenticated renders the settings page | failed | behavior not verified — the flow did not complete on the live app after 2 attempt(s) |
| SC-007 · Submitting the shortener form with a duplicate custom URL shows an error | failed | behavior not verified — the flow did not complete on the live app after 2 attempt(s) |
| SC-008 · Accessing the /create-admin page when a user already exists redirects away | failed | behavior not verified — the flow did not complete on the live app after 2 attempt(s) |
| SC-009 · Accessing a password-protected short link without the correct password shows the password form | failed | behavior not verified — the flow did not complete on the live app after 2 attempt(s) |
| SC-006 · Accessing /reset-password renders the password reset request form | discarded | test has no assertion — cannot validate behavior |
| SC-010 · Accessing /404 directly renders the not-found page | discarded | test has no assertion — cannot validate behavior |

## Run timing

Total: **41.5s** — P1 7.0s, P2 0.1s, P3 0.0s, P4 34.4s, P5 0.0s
