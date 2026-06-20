# End-to-end UI tests

Automated end-to-end tests for this app's UI. Each test was generated from the live application and verified against it in a real browser before being committed, so every test exercises a behavior that genuinely works.

## Tests
- `shorten_a_url_anonymously_on_the_homepage/` — Shorten a URL anonymously on the homepage
- `submit_shortener_form_with_empty_target_url/` — Submit shortener form with empty target URL
- `open_the_login_page_from_the_homepage/` — Open the login page from the homepage
- `login_with_wrong_credentials/` — Login with wrong credentials
- `settings_page_requires_authentication/` — Settings page requires authentication
- `reset_password_request_page_validation_with_empt/` — Reset password request page validation with empty email
- `create_admin_page_is_suppressed_once_a_user_exis/` — Create-admin page is suppressed once a user exists
- `reset_password_page_with_an_invalid_token/` — Reset-password page with an invalid token
- `homepage_displays_the_configured_site_name_and_s/` — Homepage displays the configured site name and shortener heading
- `open_the_terms_page/` — Open the Terms page
- `banned_link_page_renders/` — Banned link page renders
- `health_endpoint_returns_ok/` — Health endpoint returns OK

## How to run
Each test lives in its own folder with a `requirements.txt`.

**Run a test:**
```bash
cd tests/e2e/<test-name>
pip install -r requirements.txt
playwright install chromium
python test.py
```
