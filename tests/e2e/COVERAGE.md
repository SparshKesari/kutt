# End-to-End Test Coverage

> Functional/scenario coverage of the live app surface — not source-line coverage.

**Mode:** gap-fill — adding the missing cases

## Summary

- Existing tests in repo: **5**
- Candidate scenarios: **10** → kept after filtering: **4** (dropped 6)
- Verified live & committed: **1** · discarded 0 · failed 3
- Verify rate: **25.0%**

## Functional surface coverage

- Discovered interactive elements: **10**
- Exercised by a verified test: **0** (**0.0%**)

**Not yet covered:** Kutting edge features., Browser extentions., GitHub, Report, Log in / Sign up, Premium, The Devs, Status, Terms of Service, Report Abuse

## Coverage by feature

| Feature | Proposed | Verified |
|---|---|---|
| custom_url_alias | 2 | 0 |
| password_protected_link | 2 | 0 |
| settings_auth_guard | 1 | 1 |
| expiring_links | 1 | 0 |
| terms_page | 1 | 0 |
| banned_page | 1 | 0 |
| shortener | 1 | 0 |
| login_page_render | 1 | 0 |

## Coverage by criticality

| Criticality | Proposed | Verified |
|---|---|---|
| HIGH | 6 | 1 |
| MEDIUM | 2 | 0 |
| LOW | 2 | 0 |

## Coverage by scenario type

| Type | Proposed | Verified |
|---|---|---|
| HAPPY | 7 | 0 |
| NEGATIVE | 2 | 1 |
| EDGE | 1 | 0 |

**Coverage gaps (no scenario of this type yet):**
- banned_page: missing NEGATIVE, EDGE
- custom_url_alias: missing EDGE
- expiring_links: missing NEGATIVE, EDGE
- login_page_render: missing NEGATIVE, EDGE
- password_protected_link: missing NEGATIVE, EDGE
- settings_auth_guard: missing EDGE
- shortener: missing NEGATIVE
- terms_page: missing NEGATIVE, EDGE

## Scenarios not verified (not committed as tests)

These flows were proposed but could not be turned into a trustworthy test — surfaced here for visibility, not silently dropped.

| Scenario | Status | Why |
|---|---|---|
| SC-001 · Shorten a URL with a custom alias while logged in (happy path) | failed | behavior not verified — the flow did not complete on the live app after 2 attempt(s) |
| SC-010 · Login page renders the login form | failed | behavior not verified — the flow did not complete on the live app after 2 attempt(s) |
| SC-007 · Terms of Service page renders expected content | failed | behavior not verified — the flow did not complete on the live app after 2 attempt(s) |

## Run timing

Total: **36.2s** — P1 2.6s, P2 0.0s, P3 0.0s, P4 33.6s, P5 0.0s
