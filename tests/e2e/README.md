# End-to-end UI tests

Automated end-to-end tests for this app's UI. Each test was generated from the live application and verified against it in a real browser before being committed, so every test exercises a behavior that genuinely works.

## Tests
- `logout_returns_user_to_logged_out_homepage/` — Logout returns user to logged-out homepage
- `settings_page_requires_authentication/` — Settings page requires authentication
- `report_a_link_page_renders_report_form/` — Report a link page renders report form
- `unknown_short_link_path_shows_404_page/` — Unknown short link path shows 404 page
- `terms_page_renders/` — Terms page renders

## How to run
Each test lives in its own folder with a `requirements.txt`.

**Run a test:**
```bash
cd tests/e2e/<test-name>
pip install -r requirements.txt
playwright install chromium
python test.py
```
