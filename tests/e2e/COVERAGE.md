# End-to-End Test Coverage

> Functional/scenario coverage of the live app surface — not source-line coverage.

**Mode:** greenfield — broad first-time coverage

## Summary

- Existing tests in repo: **0**
- Candidate scenarios: **5** → kept after filtering: **4** (dropped 1)
- Verified live & committed: **4** · discarded 0 · failed 0
- Verify rate: **100.0%**

## Functional surface coverage

- Discovered interactive elements: **10**
- Exercised by a verified test: **3** (**30.0%**)

**Not yet covered:** Kutting edge features., Browser extentions., Log in / Sign up, Premium, The Devs, Status, Terms of Service

## Coverage by feature

| Feature | Proposed | Verified |
|---|---|---|
| URL shortening (core) | 1 | 1 |
| Custom alias validation | 1 | 1 |
| Authentication / login | 1 | 1 |
| Authentication / login page | 1 | 0 |
| Report abuse | 1 | 1 |

## Coverage by criticality

| Criticality | Proposed | Verified |
|---|---|---|
| HIGH | 4 | 3 |
| MEDIUM | 1 | 1 |
| LOW | 0 | 0 |

## Coverage by scenario type

| Type | Proposed | Verified |
|---|---|---|
| HAPPY | 3 | 2 |
| NEGATIVE | 2 | 2 |
| EDGE | 0 | 0 |

**Coverage gaps (no scenario of this type yet):**
- Authentication / login: missing EDGE
- Authentication / login page: missing NEGATIVE, EDGE
- Custom alias validation: missing EDGE
- Report abuse: missing NEGATIVE, EDGE
- URL shortening (core): missing NEGATIVE, EDGE

## Run timing

Total: **18.1s** — P1 1.9s, P2 0.0s, P3 0.0s, P4 16.2s, P5 0.0s
