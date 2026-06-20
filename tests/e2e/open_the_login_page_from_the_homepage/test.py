import os
import testmu
from testmu import expect, var, set_var
from playwright.async_api import Page

testmu.configure(
    build="da84d096-5427-4130-ab94-c4b47e7758ff",
    name="Web || sparshktestmuai || TC-146",
    tc_id="TC-146",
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
    async with testmu.step('Navigate to https://kutt.to/login', instruction_id='3e6c953b-b94d-4fb1-ae03-a677eee24d03'):
        await page.goto("https://kutt.to/login")
    
    async with testmu.step('Clicking the Log in / Sign up link', instruction_id='6f51f1b0-1d62-4ded-a380-0e9b4abc0fec'):
        _loc_1 = page.locator("role=link[name='Log in / Sign up']")
        
        await _loc_1.click()


if __name__ == "__main__":
    testmu.run(test)