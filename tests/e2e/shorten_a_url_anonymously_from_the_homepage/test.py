import os
import testmu
from testmu import expect, var, set_var
from playwright.async_api import Page

testmu.configure(
    build="1fbb48da-77d1-4dfc-b34e-b8ee8170fad4",
    name="Web || sparshktestmuai || TC-169",
    tc_id="TC-169",
    network=os.getenv("NETWORK", "false").lower() == "true",
    variables={"__cp_final": "true"},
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
    async with testmu.step('Navigate to https://kutt.to', instruction_id='9e6c7dd1-2488-4322-8319-a992c695d2f1'):
        await page.goto("https://kutt.to")
    
    async with testmu.step('Typing the GitHub URL into the target field', instruction_id='47a11d56-d055-4871-b515-edef3d6c92e1'):
        element_0 = page.locator("internal:role=textbox[name=\"target\"i]")
        
        await element_0.click()
        await element_0.fill("https://github.com/thedevs-network/kutt")
    
    async with testmu.step('PRIMARY: Submit/shorten button (paper-plane/arrow icon) in the URL shortener form; role=button | HINTS: inside the long URL input pill on the right end', instruction_id='a90323db-4b48-4cd0-af50-edbfaaf52863'):
        coords = await testmu.get_vision_coordinates(page, 'PRIMARY: Submit/shorten button (paper-plane/arrow icon) in the URL shortener form; role=button | HINTS: inside the long URL input pill on the right end', "click", 1282, 263)
        await page.mouse.click(coords['x'], coords['y'])
        
    
    async with testmu.step('Waiting briefly before recording task step completion', instruction_id='9c4722df-b9e1-4c83-873b-2a59bfd5d07e'):
        await page.wait_for_timeout(500)
    
    async with testmu.step('PRIMARY: a generated shortened kutt.to link is visible | HINTS: centered near the top above the URL input field Always answer true/false, nothing else.', instruction_id='044077c0-505a-4154-b161-f6dd55595ebf'):
        set_var('__cp_final', await testmu.vision_query(page, "PRIMARY: a generated shortened kutt.to link is visible | HINTS: centered near the top above the URL input field Always answer true/false, nothing else.", ""))
    
    async with testmu.step('Assertion check', instruction_id='bf2e0856-872c-4dfe-99eb-9a1b8fd7b758'):
        await testmu.verify_assertion(page, 'Assertion check', {'operator': ['equals'], 'assertion_operands': [], 'left_operand': None, 'right_operand': None, 'operands': [], 'sub_results': [{'description': 'Final verification — confirm the objective is fully achieved', 'passed': True, 'operator': 'equals', 'transforms': ['strip', 'lowercase'], 'expected': 'true', 'extracted_value': '{{__cp_final}}', 'store_key': '__cp_final', 'variable_refs': {'{{__cp_final}}': 'true'}}], 'sub_checks': [{'description': 'Final verification — confirm the objective is fully achieved', 'store_key': '__cp_final', 'expected_value': 'true', 'extracted_value': '{{__cp_final}}', 'operator': 'equals', 'transforms': ['strip', 'lowercase']}], 'composite_operator': 'and', 'claim': 'In the form, type "https://github.com/thedevs-network/kutt" into the input named "target" and submit the shortener form.\nWait for the result to render.\nDo not browse elsewhere.'})


if __name__ == "__main__":
    testmu.run(test)