import os
import testmu
from testmu import expect, var, set_var
from playwright.async_api import Page

testmu.configure(
    build="99d86a59-450d-4453-b9c7-2ed72c971a9a",
    name="Web || sparshktestmuai || TC-205",
    tc_id="TC-205",
    network=os.getenv("NETWORK", "false").lower() == "true",
    variables={"error_message_login_credentials_wrong_displayed": "true", "__cp_final": "true"},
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
    async with testmu.step('Navigate to https://kutt.to/login', instruction_id='5cb4518d-488c-4550-b7c7-1114836ad49d'):
        await page.goto("https://kutt.to/login")
    
    async with testmu.step('Typing email into the login form', instruction_id='e441ea9b-5599-478a-b921-0c719ea21706'):
        element_0 = page.locator("internal:role=textbox[name=\"Email address:\"i]")
        
        await element_0.click()
        await element_0.fill("nonexistent@example.com")
    
    async with testmu.step('Typing the password into the login form', instruction_id='2ee77f98-303f-453a-af1a-5983a16f51bf'):
        element_1 = page.locator("internal:role=textbox[name=\"Password:\"i]")
        
        await element_1.click()
        await element_1.fill("wrongpassword123")
    
    async with testmu.step('Clicking the Log in button to submit the form', instruction_id='a3171109-8d78-4248-bdc3-b80be990fd8f'):
        _loc_1 = page.locator("internal:role=button[name=\"Log in\"i]")
        
        await _loc_1.click()
    
    async with testmu.step('PRIMARY: Is an error message containing the exact text "Login credentials are wrong." visible on the page? Reply only true or false. | HINTS: under the Log in button, near the "Forgot your password?" link', instruction_id='f06a34cf-5616-40d4-8acd-689f40326087'):
        set_var('error_message_login_credentials_wrong_displayed', await testmu.vision_query(page, "PRIMARY: Is an error message containing the exact text \"Login credentials are wrong.\" visible on the page? Reply only true or false. | HINTS: under the Log in button, near the \"Forgot your password?\" link", ""))
    
    async with testmu.step('Assertion check', instruction_id='5084ecf3-6911-4aef-abcc-390d4221b518'):
        await testmu.verify_assertion(page, 'Assertion check', {'operator': ['equals'], 'assertion_operands': [], 'left_operand': None, 'right_operand': None, 'operands': [], 'sub_results': [{'description': 'Error message containing Login credentials are wrong. is displayed', 'passed': True, 'operator': 'equals', 'transforms': [], 'expected': 'true', 'extracted_value': '{{error_message_login_credentials_wrong_displayed}}', 'store_key': 'error_message_login_credentials_wrong_displayed', 'variable_refs': {'{{error_message_login_credentials_wrong_displayed}}': 'true'}}], 'sub_checks': [{'description': 'Error message containing Login credentials are wrong. is displayed', 'store_key': 'error_message_login_credentials_wrong_displayed', 'expected_value': 'true', 'extracted_value': '{{error_message_login_credentials_wrong_displayed}}', 'operator': 'equals', 'transforms': []}], 'composite_operator': 'and', 'claim': 'Assert an error message containing "Login credentials are wrong." is displayed.'})
    
    async with testmu.step('PRIMARY: an error message stating that the login credentials are wrong is visible | HINTS: below the Log in button on the login form Always answer true/false, nothing else.', instruction_id='93fe1eb8-d8dd-4d1c-bfa3-e9b56f205d91'):
        set_var('__cp_final', await testmu.vision_query(page, "PRIMARY: an error message stating that the login credentials are wrong is visible | HINTS: below the Log in button on the login form Always answer true/false, nothing else.", ""))
    
    async with testmu.step('Assertion check', instruction_id='cde00cfb-fec1-41f3-8c1b-4458ae6c24af'):
        await testmu.verify_assertion(page, 'Assertion check', {'operator': ['equals'], 'assertion_operands': [], 'left_operand': None, 'right_operand': None, 'operands': [], 'sub_results': [{'description': 'Final verification — confirm the objective is fully achieved', 'passed': True, 'operator': 'equals', 'transforms': [], 'expected': 'true', 'extracted_value': '{{__cp_final}}', 'store_key': '__cp_final', 'variable_refs': {'{{__cp_final}}': 'true'}}], 'sub_checks': [{'description': 'Final verification — confirm the objective is fully achieved', 'store_key': '__cp_final', 'expected_value': 'true', 'extracted_value': '{{__cp_final}}', 'operator': 'equals', 'transforms': []}], 'composite_operator': 'and', 'claim': 'Enter "nonexistent@example.com" in the email field and "wrongpassword123" in the password field, then submit the log in form.\nWait for the response.\nAssert an error message containing "Login credentials are wrong." is displayed.\nDo not browse elsewhere.'})


if __name__ == "__main__":
    testmu.run(test)