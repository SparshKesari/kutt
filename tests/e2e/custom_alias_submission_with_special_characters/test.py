import os
import testmu
from testmu import expect, var, set_var
from playwright.async_api import Page

testmu.configure(
    build="30d935db-c4ae-4a11-a8c6-b7bb87e8a087",
    name="Web || sparshktestmuai || TC-171",
    tc_id="TC-171",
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
    async with testmu.step('Navigate to https://kutt.to', instruction_id='a0179710-3415-4be9-9d48-2789bce68321'):
        await page.goto("https://kutt.to")
    
    async with testmu.step('Revealing advanced options', instruction_id='cb254955-ead4-463e-9409-5c6e5b50ee49'):
        _loc_1 = page.locator("internal:role=checkbox[name=\"Show advanced options\"i]")
        
        await _loc_1.click()
    
    async with testmu.step('Typing https://example.com into the target URL field', instruction_id='a21e8988-7018-403b-8749-5260eef7d4ca'):
        element_0 = page.locator("internal:role=textbox[name=\"target\"i]")
        
        await element_0.click()
        await element_0.fill("https://example.com")
    
    async with testmu.step('Typing the custom alias into the kutt.to/ field', instruction_id='6296f7a4-172e-43b7-9f96-c2bd620a4e06'):
        element_1 = page.locator("internal:role=textbox[name=\"kutt.to/\"i]")
        
        await element_1.click()
        await element_1.fill("!! invalid alias !!")
    
    async with testmu.step('PRIMARY: URL shorten submit button (paper-plane/arrow icon at right end of the target URL input); role=button | HINTS: inside the long URL field showing "https://example.com"', instruction_id='15b33a54-3a06-45c9-998b-0104185e7fc4'):
        coords = await testmu.get_vision_coordinates(page, 'PRIMARY: URL shorten submit button (paper-plane/arrow icon at right end of the target URL input); role=button | HINTS: inside the long URL field showing "https://example.com"', "click", 1284, 263)
        await page.mouse.click(coords['x'], coords['y'])
        
    
    async with testmu.step('Waiting for the shortener form response', instruction_id='2faf72e9-20a2-4a4a-85af-27cdced0325e'):
        await page.wait_for_timeout(1500)
    
    async with testmu.step('PRIMARY: an inline error message is shown under the custom alias field | HINTS: below the advanced options short-link inputs Always answer true/false, nothing else.', instruction_id='28411440-6330-4aa9-9f65-da0d696102b2'):
        set_var('__cp_final', await testmu.vision_query(page, "PRIMARY: an inline error message is shown under the custom alias field | HINTS: below the advanced options short-link inputs Always answer true/false, nothing else.", ""))
    
    async with testmu.step('Assertion check', instruction_id='0c2a1380-f2a4-49a6-a90a-d3c3232041f4'):
        await testmu.verify_assertion(page, 'Assertion check', {'operator': ['equals'], 'assertion_operands': [], 'left_operand': None, 'right_operand': None, 'operands': [], 'sub_results': [{'description': 'Final verification — confirm the objective is fully achieved', 'passed': True, 'operator': 'equals', 'transforms': [], 'expected': 'true', 'extracted_value': '{{__cp_final}}', 'store_key': '__cp_final', 'variable_refs': {'{{__cp_final}}': 'true'}}], 'sub_checks': [{'description': 'Final verification — confirm the objective is fully achieved', 'store_key': '__cp_final', 'expected_value': 'true', 'extracted_value': '{{__cp_final}}', 'operator': 'equals', 'transforms': []}], 'composite_operator': 'and', 'claim': 'Reveal advanced options via the "show_advanced" control, type "https://example.com" into the input named "target" and "!! invalid alias !!" into the input named "customurl", then submit the form.\nWait for the response.\nDo not browse elsewhere.'})


if __name__ == "__main__":
    testmu.run(test)