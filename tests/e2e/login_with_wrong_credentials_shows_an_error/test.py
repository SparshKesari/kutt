import os
import testmu
from testmu import expect, var, set_var
from playwright.async_api import Page

testmu.configure(
    build="640dfc18-9276-4c11-8990-15504b9fd09c",
    name="Web || sparshktestmuai || TC-170",
    tc_id="TC-170",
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
    async with testmu.step('Navigate to https://kutt.to/login', instruction_id='fb74e407-09cb-4a07-a3cf-b239a8b897f4'):
        await page.goto("https://kutt.to/login")
    
    async with testmu.step('Typing the email address into the login form', instruction_id='f9fa0c55-aa7a-4aef-86be-8d74c4e7443d'):
        element_0 = page.locator("internal:role=textbox[name=\"Email address:\"i]")
        
        await element_0.click()
        await element_0.fill("nouser@example.com")
    
    async with testmu.step('Typing the password into the Password field', instruction_id='911a1f9a-1441-4d16-9dbc-b72a753eff60'):
        element_1 = page.locator("internal:role=textbox[name=\"Password:\"i]")
        
        await element_1.click()
        await element_1.fill("wrongpassword123")
    
    async with testmu.step('Clicking the Log in button', instruction_id='ba55b015-683b-49d8-91b2-f18910a4be84'):
        _loc_1 = page.locator("internal:role=button[name=\"Log in\"i]")
        
        await _loc_1.click()
    
    async with testmu.step('PRIMARY: an error message indicating the login credentials are incorrect is visible | HINTS: below the Log in button Always answer true/false, nothing else.', instruction_id='cdcdc26f-0f48-424e-b45c-3fe0b4b493a4'):
        set_var('__cp_final', await testmu.vision_query(page, "PRIMARY: an error message indicating the login credentials are incorrect is visible | HINTS: below the Log in button Always answer true/false, nothing else.", ""))
    
    async with testmu.step('Assertion check', instruction_id='e59d8079-81e0-4cae-ae22-0b543ac26530'):
        await testmu.verify_assertion(page, 'Assertion check', {'operator': ['equals'], 'assertion_operands': [], 'left_operand': None, 'right_operand': None, 'operands': [], 'sub_results': [{'description': 'Final verification — confirm the objective is fully achieved', 'passed': True, 'operator': 'equals', 'transforms': [], 'expected': 'true', 'extracted_value': '{{__cp_final}}', 'store_key': '__cp_final', 'variable_refs': {'{{__cp_final}}': 'true'}}], 'sub_checks': [{'description': 'Final verification — confirm the objective is fully achieved', 'store_key': '__cp_final', 'expected_value': 'true', 'extracted_value': '{{__cp_final}}', 'operator': 'equals', 'transforms': []}], 'composite_operator': 'and', 'claim': 'Enter "nouser@example.com" in the email field and "wrongpassword123" in the password field, then submit the login form.\nWait for the response.\nDo not browse elsewhere.'})


if __name__ == "__main__":
    testmu.run(test)