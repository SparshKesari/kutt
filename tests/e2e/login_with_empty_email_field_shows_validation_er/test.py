import os
import testmu
from testmu import expect, var, set_var
from playwright.async_api import Page

testmu.configure(
    build="7e98a9ef-b79b-442e-aacb-a872be23e759",
    name="Web || sparshktestmuai || TC-250",
    tc_id="TC-250",
    network=os.getenv("NETWORK", "false").lower() == "true",
    variables={"validation_error_contains_email": "Email is not valid.", "url_still_on_login": "/login", "__cp_final": "true"},
    global_variables=[{"id": 0, "name": "email", "value": "tessa.holmgren.e6c1f496@example.com", "session_value": "tessa.holmgren.e6c1f496@example.com", "is_persist": False, "environment_id": 0, "environment_name": "No Env"}, {"id": 0, "name": "name", "value": "Tessa Holmgren", "session_value": "Tessa Holmgren", "is_persist": False, "environment_id": 0, "environment_name": "No Env"}, {"id": 0, "name": "url", "value": "https://example.com/test-link", "session_value": "https://example.com/test-link", "is_persist": False, "environment_id": 0, "environment_name": "No Env"}],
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
    async with testmu.step('Navigate to https://kutt.to/login', instruction_id='92d64207-4a39-421c-b62a-2330cd98f6b4'):
        await page.goto("https://kutt.to/login")
    
    async with testmu.step('Typing password into the Password field', instruction_id='35c7366e-a91d-4146-a1d9-6041b03cf053'):
        element_0 = page.locator("internal:role=textbox[name=\"Password:\"i]")
        variable_value_1 = var('{{secrets.user.password}}')
        
        await element_0.click()
        await element_0.fill(variable_value_1)
    
    async with testmu.step('Clicking the Log in button to submit the form', instruction_id='acabb8fb-cb07-48c5-af2a-535c1a6625f3'):
        _loc_1 = page.locator("internal:role=button[name=\"Log in\"i]")
        
        await _loc_1.click()
    
    async with testmu.step('Waiting briefly for validation state to settle', instruction_id='dd3c505d-17aa-4f30-bd59-9e3bb0480cdc'):
        await page.wait_for_timeout(500)
    
    async with testmu.step('PRIMARY: the validation error message text associated with the Email address field on the login form (the red error message near the Email address input)', instruction_id='88721398-0500-4505-b82d-75427fda562f'):
        set_var('validation_error_contains_email', await testmu.vision_query(page, "PRIMARY: the validation error message text associated with the Email address field on the login form (the red error message near the Email address input)", ""))
    
    async with testmu.step('Assertion check', instruction_id='dedec3c5-d515-4e57-b1cd-2c7cc64b2953'):
        await testmu.verify_assertion(page, 'Assertion check', {'operator': ['equals'], 'assertion_operands': [], 'left_operand': None, 'right_operand': None, 'operands': [], 'sub_results': [{'description': 'validation error message is displayed and contains text Email', 'passed': True, 'operator': 'contains', 'transforms': ['strip'], 'expected': 'Email', 'extracted_value': '{{validation_error_contains_email}}', 'store_key': 'validation_error_contains_email', 'variable_refs': {'{{validation_error_contains_email}}': 'Email is not valid.'}}], 'sub_checks': [{'description': 'validation error message is displayed and contains text Email', 'store_key': 'validation_error_contains_email', 'expected_value': 'Email', 'extracted_value': '{{validation_error_contains_email}}', 'operator': 'contains', 'transforms': ['strip']}], 'composite_operator': 'and', 'claim': "Assert that the page displays a validation error message — it must contain the text 'Email'"})
    
    async with testmu.step("Extracting whether the current page URL path still contains '/login'", instruction_id='a417c6a3-d465-4fed-adfc-55b96fb3d025'):
        set_var('url_still_on_login', page.url)
    
    async with testmu.step('Assertion check', instruction_id='2a8f16c9-7b6b-41f9-b1e8-6894d15a6292'):
        await testmu.verify_assertion(page, 'Assertion check', {'operator': ['equals'], 'assertion_operands': [], 'left_operand': None, 'right_operand': None, 'operands': [], 'sub_results': [{'description': 'current URL path', 'passed': True, 'operator': 'contains', 'transforms': ['strip'], 'expected': '/login', 'extracted_value': '{{url_still_on_login}}', 'store_key': 'url_still_on_login', 'variable_refs': {'{{url_still_on_login}}': '/login'}}], 'sub_checks': [{'description': 'current URL path', 'store_key': 'url_still_on_login', 'expected_value': '/login', 'extracted_value': '{{url_still_on_login}}', 'operator': 'contains', 'transforms': ['strip']}], 'composite_operator': 'and', 'claim': 'Assert that the page does not redirect away from /login'})
    
    async with testmu.step('PRIMARY: a red validation error message containing the word "Email" is visible below the email address field Always answer true/false, nothing else.', instruction_id='43662a3c-f1d6-4118-94bb-33d57c909948'):
        set_var('__cp_final', await testmu.vision_query(page, "PRIMARY: a red validation error message containing the word \"Email\" is visible below the email address field Always answer true/false, nothing else.", ""))
    
    async with testmu.step('Assertion check', instruction_id='ddb8b411-7c03-49ef-9534-69d68c206c4c'):
        await testmu.verify_assertion(page, 'Assertion check', {'operator': ['equals'], 'assertion_operands': [], 'left_operand': None, 'right_operand': None, 'operands': [], 'sub_results': [{'description': 'Final verification — confirm the objective is fully achieved', 'passed': True, 'operator': 'equals', 'transforms': [], 'expected': 'true', 'extracted_value': '{{__cp_final}}', 'store_key': '__cp_final', 'variable_refs': {'{{__cp_final}}': 'true'}}], 'sub_checks': [{'description': 'Final verification — confirm the objective is fully achieved', 'store_key': '__cp_final', 'expected_value': 'true', 'extracted_value': '{{__cp_final}}', 'operator': 'equals', 'transforms': []}], 'composite_operator': 'and', 'claim': 'Leave the email field blank, enter {{secrets.user.password}} in the password field, and submit the form'})


if __name__ == "__main__":
    testmu.run(test)