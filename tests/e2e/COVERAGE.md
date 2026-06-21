# End-to-End Test Coverage

> Functional/scenario coverage of the live app surface — not source-line coverage.

**Mode:** greenfield — broad first-time coverage

## Summary

- Existing tests in repo: **0**
- Candidate scenarios: **5** → kept after filtering: **5** (dropped 0)
- Verified live & committed: **5** · discarded 0 · failed 0
- Verify rate: **100.0%**

## Functional surface coverage

- Discovered interactive elements: **10**
- Exercised by a verified test: **2** (**20.0%**)

**Not yet covered:** Kutting edge features., Browser extentions., GitHub, Log in / Sign up, Premium, The Devs, Status, Terms of Service

## Coverage by feature

| Feature | Proposed | Verified |
|---|---|---|
| URL shortening (core) | 1 | 1 |
| URL shortening (validation) | 1 | 1 |
| Authentication / Login | 1 | 1 |
| Routing / 404 handling | 1 | 1 |
| Report abuse | 1 | 1 |

## Coverage by criticality

| Criticality | Proposed | Verified |
|---|---|---|
| HIGH | 3 | 3 |
| MEDIUM | 2 | 2 |
| LOW | 0 | 0 |

## Coverage by scenario type

| Type | Proposed | Verified |
|---|---|---|
| HAPPY | 2 | 2 |
| NEGATIVE | 2 | 2 |
| EDGE | 1 | 1 |

**Coverage gaps (no scenario of this type yet):**
- Authentication / Login: missing EDGE
- Report abuse: missing NEGATIVE, EDGE
- Routing / 404 handling: missing NEGATIVE
- URL shortening (core): missing NEGATIVE, EDGE
- URL shortening (validation): missing EDGE

## Run timing

Total: **19.8s** — P1 2.6s, P2 0.0s, P3 0.0s, P4 17.2s, P5 0.0s
