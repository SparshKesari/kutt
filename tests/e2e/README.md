# End-to-end UI tests

Automated end-to-end tests for this app's UI. Each test was generated from the live application and verified against it in a real browser before being committed, so every test exercises a behavior that genuinely works.

## Tests
- `shortener_form_with_a_url_containing_special_cha/` — Shortener form with a URL containing special characters is accepted

## How to run
Each test lives in its own folder with a `requirements.txt`.

**Run a test:**
```bash
cd tests/e2e/<test-name>
pip install -r requirements.txt
playwright install chromium
python test.py
```
