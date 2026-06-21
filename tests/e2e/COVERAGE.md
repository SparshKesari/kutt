# End-to-End Test Coverage

> Functional/scenario coverage of the live app surface — not source-line coverage.

**Mode:** greenfield — broad first-time coverage

## Summary

- Existing tests in repo: **0**
- Candidate scenarios: **20** → kept after filtering: **12** (dropped 8)
- Verified live & committed: **5** · discarded 0 · failed 6
- Verify rate: **41.7%**

## Functional surface coverage

- Discovered interactive elements: **0**
- Exercised by a verified test: **0** (**0.0%**)

## Coverage by feature

| Feature | Proposed | Verified |
|---|---|---|
| Authentication | 4 | 1 |
| Link management | 4 | 0 |
| Link shortening | 3 | 0 |
| Access control | 2 | 1 |
| Account security | 2 | 0 |
| API key management | 1 | 0 |
| Domain management | 1 | 0 |
| Abuse reporting | 1 | 1 |
| Error handling | 1 | 1 |
| Static content | 1 | 1 |

## Coverage by criticality

| Criticality | Proposed | Verified |
|---|---|---|
| HIGH | 13 | 2 |
| MEDIUM | 6 | 2 |
| LOW | 1 | 1 |

## Coverage by scenario type

| Type | Proposed | Verified |
|---|---|---|
| HAPPY | 11 | 3 |
| NEGATIVE | 6 | 2 |
| EDGE | 3 | 0 |

**Coverage gaps (no scenario of this type yet):**
- API key management: missing NEGATIVE, EDGE
- Abuse reporting: missing NEGATIVE, EDGE
- Access control: missing EDGE
- Account security: missing EDGE
- Domain management: missing NEGATIVE, EDGE
- Error handling: missing EDGE
- Link management: missing NEGATIVE
- Static content: missing NEGATIVE, EDGE

## Scenarios not verified (not committed as tests)

These flows were proposed but could not be turned into a trustworthy test — surfaced here for visibility, not silently dropped.

| Scenario | Status | Why |
|---|---|---|
| SC-003 · Duplicate custom URL is rejected | failed | behavior not verified — the flow did not complete on the live app after 2 attempt(s) |
| SC-005 · Login with wrong credentials shows error | aborted | Aborted by you |
| SC-009 · Admin page blocks non-admin/unauthenticated users | failed | behavior not verified — the flow did not complete on the live app after 2 attempt(s) |
| SC-010 · Generate an API key from settings | failed | behavior not verified — the flow did not complete on the live app after 2 attempt(s) |
| SC-011 · Change password with correct current password succeeds | failed | behavior not verified — the flow did not complete on the live app after 2 attempt(s) |
| SC-015 · Edit a link's target URL | failed | behavior not verified — the flow did not complete on the live app after 2 attempt(s) |
| SC-016 · Editing a link without changing any field shows error | failed | behavior not verified — the flow did not complete on the live app after 2 attempt(s) |

## Run timing

Total: **54.0s** — P1 4.0s, P2 0.1s, P3 0.0s, P4 49.9s, P5 0.0s
