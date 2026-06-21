# End-to-end UI tests

Automated end-to-end tests for this app's UI. Each test was generated from the live application and verified against it in a real browser before being committed, so every test exercises a behavior that genuinely works.

## Tests
- `login_with_empty_email_field_shows_validation_er/` — Login with empty email field shows validation error
- `accessing_banned_page_renders_the_banned_page/` — Accessing /banned page renders the banned page
- `visiting_reset_password_page_renders_the_passwor/` — Visiting /reset-password page renders the password reset request form

## How to run
Each test lives in its own folder with a `requirements.txt`.

**Run a test:**
```bash
cd tests/e2e/<test-name>
pip install -r requirements.txt
playwright install chromium
python test.py
```
