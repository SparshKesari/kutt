import os
import testmu
from testmu import expect, var, set_var
from playwright.async_api import Page

testmu.configure(
    build="c9e16d2b-7e0a-4525-9d00-c7f055f4cd8a",
    name="Web || sparshktestmuai || TC-261",
    tc_id="TC-261",
    network=os.getenv("NETWORK", "false").lower() == "true",
    variables={"page_rendered_has_email_form": "true", "page_contains_text_reset": "Reset password."},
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
    async with testmu.step('Navigate to https://kutt.to/reset-password', instruction_id='05bfe8ad-d991-4286-8289-e5623f94dd9b'):
        await page.goto("https://kutt.to/reset-password")
    
    async with testmu.step('PRIMARY: is the page rendered and contains a form with an email input field visible/present? Answer true or false based on the current screen.', instruction_id='06650638-ab18-4a1b-9cf2-89ad933f3242'):
        set_var('page_rendered_has_email_form', await testmu.vision_query(page, "PRIMARY: is the page rendered and contains a form with an email input field visible/present? Answer true or false based on the current screen.", ""))
    
    async with testmu.step('Assertion check', instruction_id='b17304e4-d70e-4c29-be5b-23f978e0fbe5'):
        await testmu.verify_assertion(page, 'Assertion check', {'operator': ['equals'], 'assertion_operands': [], 'left_operand': None, 'right_operand': None, 'operands': [], 'sub_results': [{'description': 'page is rendered and contains a form with an email input field', 'passed': True, 'operator': 'equals', 'transforms': ['strip', 'lowercase'], 'expected': 'true', 'extracted_value': '{{page_rendered_has_email_form}}', 'store_key': 'page_rendered_has_email_form', 'variable_refs': {'{{page_rendered_has_email_form}}': 'true'}}], 'sub_checks': [{'description': 'page is rendered and contains a form with an email input field', 'store_key': 'page_rendered_has_email_form', 'expected_value': 'true', 'extracted_value': '{{page_rendered_has_email_form}}', 'operator': 'equals', 'transforms': ['strip', 'lowercase']}], 'composite_operator': 'and', 'claim': 'Assert that the page is rendered and contains a form with an email input field'})
    
    async with testmu.step('PRIMARY: text on the page that contains the substring "Reset"; role=text | HINTS: look at the main heading and the form submit button', instruction_id='bf5a4a74-fb88-4895-ac64-f1ab5575ae2d'):
        set_var('page_contains_text_reset', await testmu.vision_query(page, "PRIMARY: text on the page that contains the substring \"Reset\"; role=text | HINTS: look at the main heading and the form submit button", ""))
    
    async with testmu.step('Assertion check', instruction_id='0420a7f3-9ab4-4904-aaab-476621762407'):
        await testmu.verify_assertion(page, 'Assertion check', {'operator': ['equals'], 'assertion_operands': [], 'left_operand': None, 'right_operand': None, 'operands': [], 'sub_results': [{'description': 'page contains the text Reset', 'passed': True, 'operator': 'contains', 'transforms': ['strip'], 'expected': 'Reset', 'extracted_value': '{{page_contains_text_reset}}', 'store_key': 'page_contains_text_reset', 'variable_refs': {'{{page_contains_text_reset}}': 'Reset password.'}}], 'sub_checks': [{'description': 'page contains the text Reset', 'store_key': 'page_contains_text_reset', 'expected_value': 'Reset', 'extracted_value': '{{page_contains_text_reset}}', 'operator': 'contains', 'transforms': ['strip']}], 'composite_operator': 'and', 'claim': 'Assert that the page contains the text Reset'})


if __name__ == "__main__":
    testmu.run(test)