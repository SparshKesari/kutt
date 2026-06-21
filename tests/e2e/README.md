# End-to-end UI tests

Automated end-to-end tests for this app's UI. Each test was generated from the live application and verified against it in a real browser before being committed, so every test exercises a behavior that genuinely works.

## Tests
- `shorten_a_url_anonymously_from_the_homepage/` — Shorten a URL anonymously from the homepage
- `submitting_the_shortener_with_an_invalid_target/` — Submitting the shortener with an invalid target shows an error
- `login_with_wrong_credentials_shows_error/` — Login with wrong credentials shows error
- `unknown_route_renders_the_not_found_page/` — Unknown route renders the not-found page
- `report_abuse_page_loads_its_report_form/` — Report Abuse page loads its report form

## How to run
Each test lives in its own folder with a `requirements.txt`.

**Run a test:**
```bash
cd tests/e2e/<test-name>
pip install -r requirements.txt
playwright install chromium
python test.py
```
