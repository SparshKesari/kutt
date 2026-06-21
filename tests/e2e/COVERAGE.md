# End-to-End Test Coverage

> Functional/scenario coverage of the live app surface — not source-line coverage.

**Mode:** gap-fill — adding the missing cases

## Summary

- Existing tests in repo: **5**
- Candidate scenarios: **10** → kept after filtering: **8** (dropped 2)
- Verified live & committed: **3** · discarded 0 · failed 5
- Verify rate: **37.5%**

## Functional surface coverage

- Discovered interactive elements: **0**
- Exercised by a verified test: **0** (**0.0%**)

## Coverage by feature

| Feature | Proposed | Verified |
|---|---|---|
| login | 3 | 1 |
| settings | 2 | 0 |
| shorten | 1 | 0 |
| protected link | 1 | 0 |
| banned | 1 | 1 |
| terms | 1 | 0 |
| reset-password | 1 | 1 |

## Coverage by criticality

| Criticality | Proposed | Verified |
|---|---|---|
| HIGH | 7 | 1 |
| MEDIUM | 2 | 2 |
| LOW | 1 | 0 |

## Coverage by scenario type

| Type | Proposed | Verified |
|---|---|---|
| HAPPY | 6 | 2 |
| NEGATIVE | 3 | 1 |
| EDGE | 1 | 0 |

**Coverage gaps (no scenario of this type yet):**
- banned: missing NEGATIVE, EDGE
- login: missing EDGE
- protected link: missing NEGATIVE, EDGE
- reset-password: missing NEGATIVE, EDGE
- settings: missing EDGE
- shorten: missing NEGATIVE
- terms: missing NEGATIVE, EDGE

## Scenarios not verified (not committed as tests)

These flows were proposed but could not be turned into a trustworthy test — surfaced here for visibility, not silently dropped.

| Scenario | Status | Why |
|---|---|---|
| SC-001 · Login page renders correctly and accepts valid credentials | failed | behavior not verified — the flow did not complete on the live app after 2 attempt(s) |
| SC-004 · Accessing /settings while unauthenticated redirects to logout | failed | behavior not verified — the flow did not complete on the live app after 2 attempt(s) |
| SC-005 · Accessing /settings while authenticated renders settings page | failed | behavior not verified — the flow did not complete on the live app after 2 attempt(s) |
| SC-006 · Shortening a URL with a custom alias that already exists shows error | failed | behavior not verified — the flow did not complete on the live app after 2 attempt(s) |
| SC-007 · Password-protected short link shows password form before redirecting | failed | behavior not verified — the flow did not complete on the live app after 2 attempt(s) |

## Run timing

Total: **34.3s** — P1 1.5s, P2 0.0s, P3 0.0s, P4 32.8s, P5 0.0s
