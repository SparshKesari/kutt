---
mode: testing
max_steps: 15
timeout: 120
target: chrome
headless: true
---

# Session: logout_returns_user_to_logged_out_homepage

## Step 1
While logged in, navigate to https://kutt.to/logout. Verify the session is cleared and the public homepage with the shortener form is shown. Do not browse elsewhere.
