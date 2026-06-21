---
mode: testing
max_steps: 15
timeout: 120
target: ws
ws_endpoint: >-
  wss://cdp.lambdatest.com/playwright?capabilities=%7B%22browserName%22%3A%20%22Chrome%22%2C%20%22browserVersion%22%3A%20%22latest%22%2C%20%22LT%3AOptions%22%3A%20%7B%22platform%22%3A%20%22Windows%2010%22%2C%20%22name%22%3A%20%22login_with_empty_email_field_shows_validation_er%22%2C%20%22user%22%3A%20%22sparshktestmuai%22%2C%20%22accessKey%22%3A%20%22LT_3gtC3RWV3ygugS2E22KOWJHAW0WfHXTjr84VnWEdb4bi3L6%22%2C%20%22network%22%3A%20true%2C%20%22video%22%3A%20true%2C%20%22console%22%3A%20true%2C%20%22tunnel%22%3A%20false%2C%20%22tunnelName%22%3A%20%22%22%2C%20%22playwrightClientVersion%22%3A%20%221.61.0%22%7D%7D
headless: true
local_context: >-
  # Automated QA test context


  You are testing this app with disposable QA test data generated for this run.
  Use it freely; never use real personal data.


  ## Test data (also available as variables: {{email}}, {{password}}, {{name}},
  {{url}})

  - Email: tessa.holmgren.e6c1f496@example.com

  - Password: KneLEt8w0UoXc9!

  - Name / username: Tessa Holmgren

  - A URL for any URL/link field: https://example.com/test-link


  ## Getting past a sign-in wall

  If an action or page requires being signed in:

  1. If a sign-up / register option exists, create an account with the email and
  password above (and the name if asked), then continue the task.

  2. Otherwise log in with the email and password above.

  Treat this data as valid; fill required fields with realistic values instead
  of leaving them blank.
variables:
  global.email:
    value: tessa.holmgren.e6c1f496@example.com
    secret: false
    syntax: '{{email}}'
    type: global
  secrets.user.password:
    value: KneLEt8w0UoXc9!
    secret: true
    syntax: '{{password}}'
    type: secret
  global.name:
    value: Tessa Holmgren
    secret: false
    syntax: '{{name}}'
    type: global
  global.url:
    value: https://example.com/test-link
    secret: false
    syntax: '{{url}}'
    type: global
---

# Session: login_with_empty_email_field_shows_validation_er

## Step 1
Navigate to https://kutt.to/login. Leave the email field blank, enter {{password}} in the password field, and submit the form. Assert that the page displays a validation error message — it must contain the text 'Email' — without redirecting away from /login. Do not browse elsewhere.
