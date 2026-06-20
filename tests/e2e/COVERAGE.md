# End-to-End Test Coverage

> Functional/scenario coverage of the live app surface — not source-line coverage.

**Mode:** greenfield — broad first-time coverage

## Summary

- Existing tests in repo: **0**
- Candidate scenarios: **20** → kept after filtering: **12** (dropped 8)
- Verified live & committed: **12** · discarded 0 · failed 0
- Verify rate: **100.0%**

## Functional surface coverage

- Discovered interactive elements: **0**
- Exercised by a verified test: **0** (**0.0%**)

## Coverage by feature

| Feature | Proposed | Verified |
|---|---|---|
| Link shortening validation | 2 | 1 |
| Authorization - protected pages | 2 | 1 |
| Link shortening (core) | 1 | 1 |
| Authentication - login page | 1 | 1 |
| Authentication - login | 1 | 1 |
| Authentication - login validation | 1 | 0 |
| Authorization - admin access | 1 | 0 |
| Report link | 1 | 0 |
| Static content - terms | 1 | 1 |
| Link redirect - not found | 1 | 0 |
| Banned link notice | 1 | 1 |
| Authentication - logout | 1 | 0 |
| Password reset request | 1 | 1 |
| Admin setup guard | 1 | 1 |
| Password reset - token handling | 1 | 1 |
| Email verification | 1 | 0 |
| Homepage rendering | 1 | 1 |
| Health check | 1 | 1 |

## Coverage by criticality

| Criticality | Proposed | Verified |
|---|---|---|
| HIGH | 8 | 5 |
| MEDIUM | 9 | 4 |
| LOW | 3 | 3 |

## Coverage by scenario type

| Type | Proposed | Verified |
|---|---|---|
| HAPPY | 7 | 5 |
| NEGATIVE | 8 | 4 |
| EDGE | 5 | 3 |

**Coverage gaps (no scenario of this type yet):**
- Admin setup guard: missing NEGATIVE
- Authentication - login: missing EDGE
- Authentication - login page: missing NEGATIVE, EDGE
- Authentication - login validation: missing NEGATIVE
- Authentication - logout: missing NEGATIVE, EDGE
- Authorization - admin access: missing EDGE
- Authorization - protected pages: missing EDGE
- Banned link notice: missing NEGATIVE
- Email verification: missing EDGE
- Health check: missing NEGATIVE, EDGE
- Homepage rendering: missing NEGATIVE, EDGE
- Link redirect - not found: missing EDGE
- Link shortening (core): missing NEGATIVE, EDGE
- Password reset - token handling: missing NEGATIVE
- Password reset request: missing EDGE
- Report link: missing NEGATIVE, EDGE
- Static content - terms: missing NEGATIVE, EDGE

## Run timing

Total: **58.6s** — P1 5.7s, P2 0.1s, P3 0.0s, P4 52.8s, P5 0.0s
