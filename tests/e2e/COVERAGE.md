# End-to-End Test Coverage

> Functional/scenario coverage of the live app surface — not source-line coverage.

**Mode:** gap-fill — adding the missing cases

## Summary

- Existing tests in repo: **5**
- Candidate scenarios: **6** → kept after filtering: **4** (dropped 2)
- Verified live & committed: **1** · discarded 0 · failed 3
- Verify rate: **25.0%**

## Functional surface coverage

- Discovered interactive elements: **10**
- Exercised by a verified test: **0** (**0.0%**)

**Not yet covered:** Kutting edge features., Browser extentions., GitHub, Report, Log in / Sign up, Premium, The Devs, Status, Terms of Service, Report Abuse

## Coverage by feature

| Feature | Proposed | Verified |
|---|---|---|
| shorten_with_custom_alias | 2 | 0 |
| password_protected_link | 1 | 0 |
| settings_auth_guard | 1 | 1 |
| terms_page | 1 | 0 |
| link_expiration | 1 | 0 |

## Coverage by criticality

| Criticality | Proposed | Verified |
|---|---|---|
| HIGH | 4 | 1 |
| MEDIUM | 2 | 0 |
| LOW | 0 | 0 |

## Coverage by scenario type

| Type | Proposed | Verified |
|---|---|---|
| HAPPY | 3 | 0 |
| NEGATIVE | 2 | 1 |
| EDGE | 1 | 0 |

**Coverage gaps (no scenario of this type yet):**
- link_expiration: missing NEGATIVE
- password_protected_link: missing NEGATIVE, EDGE
- settings_auth_guard: missing EDGE
- shorten_with_custom_alias: missing EDGE
- terms_page: missing NEGATIVE, EDGE

## Scenarios not verified (not committed as tests)

These flows were proposed but could not be turned into a trustworthy test — surfaced here for visibility, not silently dropped.

| Scenario | Status | Why |
|---|---|---|
| SC-001 · Shorten a URL with a custom alias while logged in (happy path) | failed | behavior not verified — the flow did not complete on the live app after 2 attempt(s) |
| SC-003 · Submitting the shortener form with a password-protected link (happy path) | failed | behavior not verified — the flow did not complete on the live app after 2 attempt(s) |
| SC-005 · Terms of Service page loads and displays expected content | failed | behavior not verified — the flow did not complete on the live app after 2 attempt(s) |

## Run timing

Total: **28.2s** — P1 2.6s, P2 0.0s, P3 0.0s, P4 25.6s, P5 0.0s
