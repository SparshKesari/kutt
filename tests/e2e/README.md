# End-to-end UI tests

Automated end-to-end tests for this app's UI. Each test was generated from the live application and verified against it in a real browser before being committed, so every test exercises a behavior that genuinely works.

## Tests
- `shorten_a_url_anonymously_from_the_homepage/` — Shorten a URL anonymously from the homepage
- `custom_alias_submission_with_special_characters/` — Custom alias submission with special characters is rejected
- `login_with_wrong_credentials_shows_an_error/` — Login with wrong credentials shows an error
- `report_abuse_page_is_reachable_from_the_homepage/` — Report Abuse page is reachable from the homepage

## How to run
Each test lives in its own folder with a `requirements.txt`.

**Run a test:**
```bash
cd tests/e2e/<test-name>
pip install -r requirements.txt
playwright install chromium
python test.py
```
