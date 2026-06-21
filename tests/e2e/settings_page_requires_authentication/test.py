import os
import testmu
from testmu import expect, var, set_var
from playwright.async_api import Page

testmu.configure(
    build="702d35b6-4db2-45af-bb49-22058d1d7a02",
    name="Web || sparshktestmuai || TC-180",
    tc_id="TC-180",
    network=os.getenv("NETWORK", "false").lower() == "true",
    variables={"redirected_to_login_flow_not_settings": "true", "__cp_final": "true"},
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
    async with testmu.step('Navigate to https://kutt.to/settings', instruction_id='d9e6df16-0679-4ad4-ba33-f70d1895be41'):
        await page.goto("https://kutt.to/settings")
    
    async with testmu.step('Waiting for the redirect to complete', instruction_id='6b81ab9e-c214-4ec0-853f-1f26696c15ee'):
        await page.wait_for_timeout(2000)
    
    async with testmu.step('Determining whether the current URL indicates a login/logout flow rather than the /settings page after navigating to https://kutt.to/settings.', instruction_id='2e947216-07dc-4f6d-a0e5-9e4393d99861'):
        set_var('redirected_to_login_flow_not_settings', page.url)
    
    async with testmu.step('Assertion check', instruction_id='c0e11a0e-ae24-444f-afe3-6c93a6827a24'):
        await testmu.verify_assertion(page, 'Assertion check', {'operator': ['equals'], 'assertion_operands': [], 'left_operand': None, 'right_operand': None, 'operands': [], 'sub_results': [{'description': 'Current page URL indicates logout/login flow (and not the settings page content) after navigating to https://kutt.to/settings', 'passed': True, 'operator': 'equals', 'transforms': ['strip', 'lowercase'], 'expected': 'true', 'extracted_value': '{{redirected_to_login_flow_not_settings}}', 'store_key': 'redirected_to_login_flow_not_settings', 'variable_refs': {'{{redirected_to_login_flow_not_settings}}': 'true'}}], 'sub_checks': [{'description': 'Current page URL indicates logout/login flow (and not the settings page content) after navigating to https://kutt.to/settings', 'store_key': 'redirected_to_login_flow_not_settings', 'expected_value': 'true', 'extracted_value': '{{redirected_to_login_flow_not_settings}}', 'operator': 'equals', 'transforms': ['strip', 'lowercase']}], 'composite_operator': 'and', 'claim': 'Verify the request is redirected to the logout/login flow rather than showing settings content.'})
    
    async with testmu.step('PRIMARY: a "Log in" form is visible | HINTS: center of page with email and password fields Always answer true/false, nothing else.', instruction_id='37e092a8-f0d7-41bd-be01-7cf9debd5ec7'):
        set_var('__cp_final', await testmu.vision_query(page, "PRIMARY: a \"Log in\" form is visible | HINTS: center of page with email and password fields Always answer true/false, nothing else.", ""))
    
    async with testmu.step('Assertion check', instruction_id='8fa26253-e68a-4a59-840b-aa9c39d1c33c'):
        await testmu.verify_assertion(page, 'Assertion check', {'operator': ['equals'], 'assertion_operands': [], 'left_operand': None, 'right_operand': None, 'operands': [], 'sub_results': [{'description': 'Final verification — confirm the objective is fully achieved', 'passed': True, 'operator': 'equals', 'transforms': ['strip', 'lowercase'], 'expected': 'true', 'extracted_value': '{{__cp_final}}', 'store_key': '__cp_final', 'variable_refs': {'{{__cp_final}}': 'true'}}], 'sub_checks': [{'description': 'Final verification — confirm the objective is fully achieved', 'store_key': '__cp_final', 'expected_value': 'true', 'extracted_value': '{{__cp_final}}', 'operator': 'equals', 'transforms': ['strip', 'lowercase']}], 'composite_operator': 'and', 'claim': 'While logged out, navigate to https://kutt.to/settings. Verify the request is redirected to the logout/login flow rather than showing settings content. Do not browse elsewhere.'})


if __name__ == "__main__":
    testmu.run(test)