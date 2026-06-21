---
mode: testing
max_steps: 15
timeout: 120
target: chrome
headless: true
---

# Session: accessing_banned_renders_the_banned_page

## Step 1
Navigate directly to /banned and assert that the page contains the word 'banned' (case-insensitive) in a heading or body text. Do not browse elsewhere.
