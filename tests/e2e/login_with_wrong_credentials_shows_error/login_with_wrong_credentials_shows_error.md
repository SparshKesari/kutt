---
mode: testing
max_steps: 15
timeout: 120
target: ws
ws_endpoint: >-
  wss://cdp.lambdatest.com/playwright?capabilities=%7B%22browserName%22%3A%20%22Chrome%22%2C%20%22browserVersion%22%3A%20%22latest%22%2C%20%22LT%3AOptions%22%3A%20%7B%22platform%22%3A%20%22Windows%2010%22%2C%20%22name%22%3A%20%22login_with_wrong_credentials_shows_error%22%2C%20%22user%22%3A%20%22sparshktestmuai%22%2C%20%22accessKey%22%3A%20%22LT_3gtC3RWV3ygugS2E22KOWJHAW0WfHXTjr84VnWEdb4bi3L6%22%2C%20%22network%22%3A%20true%2C%20%22video%22%3A%20true%2C%20%22console%22%3A%20true%2C%20%22tunnel%22%3A%20false%2C%20%22tunnelName%22%3A%20%22%22%2C%20%22playwrightClientVersion%22%3A%20%221.61.0%22%7D%7D
headless: true
---

# Session: login_with_wrong_credentials_shows_error

## Step 1
Navigate to https://kutt.to/login. Enter "nonexistent@example.com" in the email field and "wrongpassword123" in the password field, then submit the log in form. Wait for the response. Assert an error message containing "Login credentials are wrong." is displayed. Do not browse elsewhere.
