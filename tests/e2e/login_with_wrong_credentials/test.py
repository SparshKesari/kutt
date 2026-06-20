import os
import testmu
from testmu import expect, var, set_var
from playwright.async_api import Page

testmu.configure(
    build="2fe2c390-2791-47c1-84c8-1d797f523002",
    name="Web || sparshktestmuai || TC-144",
    tc_id="TC-144",
    network=os.getenv("NETWORK", "false").lower() == "true",
    default_action_timeout_ms=10000,
    default_navigation_timeout_ms=30000,
    kane_run_v4=True,
)

async def _resolve_ranked_locator(page, locators, description=""):
    """Return the first locator in *locators* that matches at least one element.

    Mirrors Selenium's ranked-selector iteration: tries each locator in the
    order supplied and stops at the first match, preserving selector rank
    priority rather than DOM order (which .or_().first would use).

    When no locator resolves:
      - description provided (V3 path): returns ``testmu.locator(page,
        description=description)`` — a VisionLocator that triggers the heal
        cascade when its action method is awaited.
      - description omitted (V4 path): raises ``TimeoutError``.
    """
    for _loc in locators:
        if await _loc.count() > 0:
            return _loc
    if description:
        import testmu
        return testmu.locator(page, description=description)
    raise TimeoutError("ranked locator resolution exhausted — no selector matched")


@testmu.test
async def test(page: Page):
    async with testmu.step('Open https://kaneai-playground.lambdatest.io/'):
        await page.goto("https://kaneai-playground.lambdatest.io/")
    
    async with testmu.step('Clicking Log in / Sign up to open the login page', instruction_id='dfacf519-e0ab-4828-b681-192b9c77fc4d'):
        _loc_1 = page.locator("internal:role=link[name=\"Log in / Sign up\"i]")
        
        await _loc_1.click()
    
    async with testmu.step('Typing the email into the login form', instruction_id='585bbdea-3f4c-4330-9c21-39e69a180995'):
        element_0 = page.locator("internal:role=textbox[name=\"Email address:\"i]")
        
        await element_0.click()
        await element_0.fill("nonexistent@example.com")


if __name__ == "__main__":
    testmu.run(test)