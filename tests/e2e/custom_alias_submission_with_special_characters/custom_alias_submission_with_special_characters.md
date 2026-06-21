---
mode: testing
max_steps: 15
timeout: 120
target: ws
ws_endpoint: >-
  wss://cdp.lambdatest.com/playwright?capabilities=%7B%22browserName%22%3A%20%22Chrome%22%2C%20%22browserVersion%22%3A%20%22latest%22%2C%20%22LT%3AOptions%22%3A%20%7B%22platform%22%3A%20%22Windows%2010%22%2C%20%22name%22%3A%20%22custom_alias_submission_with_special_characters%22%2C%20%22user%22%3A%20%22sparshktestmuai%22%2C%20%22accessKey%22%3A%20%22LT_3gtC3RWV3ygugS2E22KOWJHAW0WfHXTjr84VnWEdb4bi3L6%22%2C%20%22network%22%3A%20true%2C%20%22video%22%3A%20true%2C%20%22console%22%3A%20true%2C%20%22tunnel%22%3A%20false%2C%20%22tunnelName%22%3A%20%22%22%2C%20%22playwrightClientVersion%22%3A%20%221.61.0%22%7D%7D
headless: true
---

# Session: custom_alias_submission_with_special_characters

## Step 1
Start at https://kutt.to. Reveal advanced options via the "show_advanced" control, type "https://example.com" into the input named "target" and "!! invalid alias !!" into the input named "customurl", then submit the form. Wait for the response. Do not browse elsewhere.
