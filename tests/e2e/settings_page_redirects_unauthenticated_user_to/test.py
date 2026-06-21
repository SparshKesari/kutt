import os
import testmu
from testmu import expect, var, set_var
from playwright.async_api import Page

testmu.configure(
    build="181a33b1-7119-4ef0-a4c6-b7cb01d8538b",
    name="Access Settings Page Without Login",
    tc_id="TC-242",
    network=os.getenv("NETWORK", "false").lower() == "true",
    variables={"shortened_url": "kutt.to/dkxBuY"},
    global_variables=[{"id": 0, "name": "email", "value": "priya.nambiar.a0d1b389@example.com", "session_value": "priya.nambiar.a0d1b389@example.com", "is_persist": False, "environment_id": 0, "environment_name": "No Env"}, {"id": 0, "name": "name", "value": "Priya Nambiar", "session_value": "Priya Nambiar", "is_persist": False, "environment_id": 0, "environment_name": "No Env"}, {"id": 0, "name": "url", "value": "https://www.example-testsite.com/sample/page?ref=qa&session=42", "session_value": "https://www.example-testsite.com/sample/page?ref=qa&session=42", "is_persist": False, "environment_id": 0, "environment_name": "No Env"}],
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
    async with testmu.step('Navigate to https://kutt.to/settings', instruction_id='7c5a410c-58c1-410d-9feb-bf0d09eb21b7'):
        await page.goto("https://kutt.to/settings")
    
    async with testmu.step('Typing the long URL into the Kutt input', instruction_id='13192edd-67c2-4755-b528-77b3fa28dc05'):
        element_0 = page.locator("internal:role=textbox[name=\"target\"i]")
        
        await element_0.click()
        await element_0.fill("https://www.example-testsite.com/sample/page?ref=qa&session=42")
    
    async with testmu.step('PRIMARY: shorten/submit arrow button inside the long URL input; role=button; text="" | HINTS: paper-plane/arrow icon at the right end of the URL field', instruction_id='a0cc22d7-dda3-4157-847c-b9a123c0b98c'):
        coords = await testmu.get_vision_coordinates(page, 'PRIMARY: shorten/submit arrow button inside the long URL input; role=button; text="" | HINTS: paper-plane/arrow icon at the right end of the URL field', "click", 1284, 261)
        await page.mouse.click(coords['x'], coords['y'])
        
    
    async with testmu.step('PRIMARY: the generated shortened link URL shown at the top of the page after shortening (the text that starts with "kutt.to/"), not the long URL in the input field', instruction_id='30af7e32-3c48-402d-a641-0e4731dbae49'):
        set_var('shortened_url', await testmu.vision_query(page, "PRIMARY: the generated shortened link URL shown at the top of the page after shortening (the text that starts with \"kutt.to/\"), not the long URL in the input field", ""))


if __name__ == "__main__":
    testmu.run(test)