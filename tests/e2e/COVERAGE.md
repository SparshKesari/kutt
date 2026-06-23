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
| shorten_with_custom_alias | 2 | 0 |
| password_protected_link | 2 | 0 |
| settings_page | 2 | 0 |
| terms_page | 1 | 0 |
| shorten | 1 | 1 |
| banned_page | 1 | 0 |
| link_expiry | 1 | 0 |

## Coverage by criticality

| Criticality | Proposed | Verified |
|---|---|---|
| HIGH | 7 | 1 |
| MEDIUM | 3 | 0 |
| LOW | 0 | 0 |

## Coverage by scenario type

| Type | Proposed | Verified |
|---|---|---|
| HAPPY | 5 | 0 |
| NEGATIVE | 4 | 1 |
| EDGE | 1 | 0 |

**Coverage gaps (no scenario of this type yet):**
- banned_page: missing NEGATIVE, EDGE
- link_expiry: missing NEGATIVE
- password_protected_link: missing EDGE
- settings_page: missing EDGE
- shorten: missing EDGE
- shorten_with_custom_alias: missing EDGE
- terms_page: missing NEGATIVE, EDGE

## Scenarios not verified (not committed as tests)

These flows were proposed but could not be turned into a trustworthy test — surfaced here for visibility, not silently dropped.

| Scenario | Status | Why |
|---|---|---|
| SC-001 · Shorten a URL with a custom alias while logged in (happy path) | failed | behavior not verified — the flow did not complete on the live app after 2 attempt(s) |
| SC-002 · Shorten a URL with a custom alias that is already taken shows an error | failed | behavior not verified — the flow did not complete on the live app after 2 attempt(s) |
| SC-005 · Settings page is accessible and renders after login | failed | behavior not verified — the flow did not complete on the live app after 2 attempt(s) |
| SC-006 · Accessing the settings page while unauthenticated redirects to logout/login | failed | behavior not verified — the flow did not complete on the live app after 2 attempt(s) |
| SC-007 · Terms of Service page loads correctly | failed | behavior not verified — the flow did not complete on the live app after 2 attempt(s) |
| SC-009 · Banned page renders for the /banned route | failed | behavior not verified — the flow did not complete on the live app after 2 attempt(s) |
| SC-010 · Submitting the shortener form with an expire_in value in the past or immediate boundary | failed | behavior not verified — the flow did not complete on the live app after 2 attempt(s) |

## Run timing

Total: **41.6s** — P1 4.4s, P2 0.0s, P3 0.0s, P4 37.2s, P5 0.0s
