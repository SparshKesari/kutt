# End-to-End Test Coverage

> Functional/scenario coverage of the live app surface — not source-line coverage.

**Mode:** gap-fill — adding the missing cases

## Summary

- Existing tests in repo: **5**
- Candidate scenarios: **10** → kept after filtering: **8** (dropped 2)
- Verified live & committed: **1** · discarded 0 · failed 7
- Verify rate: **12.5%**

## Functional surface coverage

- Discovered interactive elements: **10**
- Exercised by a verified test: **0** (**0.0%**)

**Not yet covered:** Kutting edge features., Browser extentions., GitHub, Report, Log in / Sign up, Premium, The Devs, Status, Terms of Service, Report Abuse

## Coverage by feature

| Feature | Proposed | Verified |
|---|---|---|
| custom_url_shortening | 2 | 0 |
| password_protected_links | 2 | 0 |
| settings_page_auth_guard | 1 | 0 |
| settings_page | 1 | 0 |
| terms_page | 1 | 0 |
| url_shortening_edge_cases | 1 | 1 |
| link_expiry | 1 | 0 |
| banned_page | 1 | 0 |

## Coverage by criticality

| Criticality | Proposed | Verified |
|---|---|---|
| HIGH | 7 | 1 |
| MEDIUM | 3 | 0 |
| LOW | 0 | 0 |

## Coverage by scenario type

| Type | Proposed | Verified |
|---|---|---|
| HAPPY | 6 | 0 |
| NEGATIVE | 3 | 0 |
| EDGE | 1 | 1 |

**Coverage gaps (no scenario of this type yet):**
- banned_page: missing NEGATIVE, EDGE
- custom_url_shortening: missing EDGE
- link_expiry: missing NEGATIVE, EDGE
- password_protected_links: missing EDGE
- settings_page: missing NEGATIVE, EDGE
- settings_page_auth_guard: missing EDGE
- terms_page: missing NEGATIVE, EDGE
- url_shortening_edge_cases: missing NEGATIVE

## Scenarios not verified (not committed as tests)

These flows were proposed but could not be turned into a trustworthy test — surfaced here for visibility, not silently dropped.

| Scenario | Status | Why |
|---|---|---|
| SC-001 · Shorten a URL with a custom alias while logged in (happy path) | failed | behavior not verified — the flow did not complete on the live app after 2 attempt(s) |
| SC-002 · Shorten with a custom alias that is already taken shows error | failed | behavior not verified — the flow did not complete on the live app after 2 attempt(s) |
| SC-004 · Password-protected link with wrong password shows error | failed | behavior not verified — the flow did not complete on the live app after 2 attempt(s) |
| SC-005 · Accessing /settings redirects unauthenticated user to logout/login | failed | behavior not verified — the flow did not complete on the live app after 2 attempt(s) |
| SC-006 · Logged-in user views settings page successfully | failed | behavior not verified — the flow did not complete on the live app after 2 attempt(s) |
| SC-007 · Terms of Service page loads with expected content | failed | behavior not verified — the flow did not complete on the live app after 2 attempt(s) |
| SC-010 · Banned link page renders correctly when visiting a banned short link | failed | behavior not verified — the flow did not complete on the live app after 2 attempt(s) |

## Run timing

Total: **42.2s** — P1 4.7s, P2 0.0s, P3 0.0s, P4 37.5s, P5 0.0s
