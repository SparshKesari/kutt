import os
import testmu
from testmu import expect, var, set_var
from playwright.async_api import Page

testmu.configure(
    build="66a9d9d3-c7ad-425c-b630-daae6c9c1677",
    name="Generate Short URL Without Target",
    tc_id="TC-141",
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
    async with testmu.step('Navigate to https://kutt.to/', instruction_id='0aab28de-48e0-43a7-b83a-8c81f37c37b2'):
        await page.goto("https://kutt.to/")
    
    async with testmu.step('PRIMARY: URL shortener submit/create button (paper-plane/arrow icon) at the right end of the long URL input; role=button | HINTS: inside the rounded white input under the heading "Kutt your links shorter."', instruction_id='3316f972-4fc0-45fd-9d5b-257b7cab7a8f'):
        coords = await testmu.get_vision_coordinates(page, 'PRIMARY: URL shortener submit/create button (paper-plane/arrow icon) at the right end of the long URL input; role=button | HINTS: inside the rounded white input under the heading "Kutt your links shorter."', "click", 1290, 262)
        await page.mouse.click(coords['x'], coords['y'])
        


if __name__ == "__main__":
    testmu.run(test)