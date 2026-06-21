---
mode: testing
max_steps: 15
timeout: 120
target: chrome
headless: true
---

# Session: settings_page_requires_authentication

## Step 1
While logged out, navigate to https://kutt.to/settings. Verify the request is redirected to the logout/login flow rather than showing settings content. Do not browse elsewhere.
