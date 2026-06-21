import os
import testmu
from testmu import expect, var, set_var
from playwright.async_api import Page

testmu.configure(
    build="220a603f-1e9e-4107-9dbf-e195834d952d",
    name="Web || sparshktestmuai || TC-231",
    tc_id="TC-231",
    network=os.getenv("NETWORK", "false").lower() == "true",
    variables={"short_url": "kutt.to/5c53Ev"},
    global_variables=[{"id": 0, "name": "email", "value": "delia.forsythe.7befea69@example.com", "session_value": "delia.forsythe.7befea69@example.com", "is_persist": False, "environment_id": 0, "environment_name": "No Env"}, {"id": 0, "name": "name", "value": "Delia Forsythe", "session_value": "Delia Forsythe", "is_persist": False, "environment_id": 0, "environment_name": "No Env"}, {"id": 0, "name": "url", "value": "https://example-test-target.com/path?ref=qa&session=42", "session_value": "https://example-test-target.com/path?ref=qa&session=42", "is_persist": False, "environment_id": 0, "environment_name": "No Env"}],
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
    async with testmu.step('Navigate to https://kutt.to/settings', instruction_id='14a4cccb-8bf2-4a50-8dc2-a3408f75f9c3'):
        await page.goto("https://kutt.to/settings")
    
    async with testmu.step('Typing the long URL into the shortener field', instruction_id='94a26483-d2f0-4b75-892f-6b61d7020fb0'):
        element_0 = page.locator("internal:role=textbox[name=\"target\"i]")
        
        await element_0.click()
        await element_0.fill("https://example-test-target.com/path?ref=qa&session=42")
    
    async with testmu.step('Press Enter', instruction_id='8fe6be7a-bbdf-4c98-8edd-938927235d51'):
        await page.wait_for_timeout(500)
        await page.keyboard.press('Enter')
    
    async with testmu.step('Clicking Copy to copy the generated short link', instruction_id='4ea4216f-6d31-4671-a642-38ce37cfe94a'):
        _loc_1 = page.locator("internal:role=button[name=\"Copy\"i]")
        
        await _loc_1.click()
    
    async with testmu.step('PRIMARY: generated short link URL text (e.g., "kutt.to/5c53Ev"); role=text | HINTS: top-center above the long URL input, next to the copy icon', instruction_id='7770c0b6-5448-4a08-bb67-273582a8cfe4'):
        set_var('short_url', await testmu.vision_query(page, "PRIMARY: generated short link URL text (e.g., \"kutt.to/5c53Ev\"); role=text | HINTS: top-center above the long URL input, next to the copy icon", ""))


if __name__ == "__main__":
    testmu.run(test)