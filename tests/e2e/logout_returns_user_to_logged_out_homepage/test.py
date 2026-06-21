import os
import testmu
from testmu import expect, var, set_var
from playwright.async_api import Page

testmu.configure(
    build="c9d7d1a4-7648-46c3-8827-eb6d836e95a7",
    name="Logout and Verify Session Clearance",
    tc_id="TC-182",
    network=os.getenv("NETWORK", "false").lower() == "true",
    variables={"logged_out_homepage_shortener_form_visible": "true", "__cp_final": "true"},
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
    async with testmu.step('Navigate to https://kutt.to', instruction_id='4fbd3a95-9291-40dc-acc5-3ec6ad05ed6b'):
        await page.goto("https://kutt.to")
    
    async with testmu.step('Navigate to https://kutt.to/logout', instruction_id='d1657546-065e-40ef-9e57-435d69742092'):
        await page.goto("https://kutt.to/logout")
    
    async with testmu.step('Navigate to https://kutt.to/', instruction_id='606fc60e-7392-4cd1-bffd-f2586f6b054a'):
        await page.goto("https://kutt.to/")
    
    async with testmu.step('PRIMARY: Determine whether the session appears cleared (user is logged out) AND the public Kutt homepage shortener form is visible (the main input with placeholder text "Paste your long URL" and a send/arrow button). Return only true or false.', instruction_id='fd4401cf-9968-43ab-859a-fd9d472c3121'):
        set_var('logged_out_homepage_shortener_form_visible', await testmu.vision_query(page, "PRIMARY: Determine whether the session appears cleared (user is logged out) AND the public Kutt homepage shortener form is visible (the main input with placeholder text \"Paste your long URL\" and a send/arrow button). Return only true or false.", ""))
    
    async with testmu.step('Assertion check', instruction_id='74f104ff-d2e2-4850-841d-683daa663123'):
        await testmu.verify_assertion(page, 'Assertion check', {'operator': ['equals'], 'assertion_operands': [], 'left_operand': None, 'right_operand': None, 'operands': [], 'sub_results': [{'description': 'Session appears cleared (user is logged out) and the public homepage with the shortener form is shown', 'passed': True, 'operator': 'equals', 'transforms': [], 'expected': 'true', 'extracted_value': '{{logged_out_homepage_shortener_form_visible}}', 'store_key': 'logged_out_homepage_shortener_form_visible', 'variable_refs': {'{{logged_out_homepage_shortener_form_visible}}': 'true'}}], 'sub_checks': [{'description': 'Session appears cleared (user is logged out) and the public homepage with the shortener form is shown', 'store_key': 'logged_out_homepage_shortener_form_visible', 'expected_value': 'true', 'extracted_value': '{{logged_out_homepage_shortener_form_visible}}', 'operator': 'equals', 'transforms': []}], 'composite_operator': 'and', 'claim': 'Verify the session is cleared and the public homepage with the shortener form is shown.'})
    
    async with testmu.step('PRIMARY: a login form with Email address and Password fields is visible | HINTS: centered main content Always answer true/false, nothing else.', instruction_id='6717fdd0-3e40-4dcc-9a30-348bc151b183'):
        set_var('__cp_final', await testmu.vision_query(page, "PRIMARY: a login form with Email address and Password fields is visible | HINTS: centered main content Always answer true/false, nothing else.", ""))
    
    async with testmu.step('Assertion check', instruction_id='96a9c41f-af32-4ba1-ba35-56f45d64bf9b'):
        await testmu.verify_assertion(page, 'Assertion check', {'operator': ['equals'], 'assertion_operands': [], 'left_operand': None, 'right_operand': None, 'operands': [], 'sub_results': [{'description': 'Final verification — confirm the objective is fully achieved', 'passed': True, 'operator': 'equals', 'transforms': [], 'expected': 'true', 'extracted_value': '{{__cp_final}}', 'store_key': '__cp_final', 'variable_refs': {'{{__cp_final}}': 'true'}}], 'sub_checks': [{'description': 'Final verification — confirm the objective is fully achieved', 'store_key': '__cp_final', 'expected_value': 'true', 'extracted_value': '{{__cp_final}}', 'operator': 'equals', 'transforms': []}], 'composite_operator': 'and', 'claim': 'While logged in, navigate to https://kutt.to/logout. Verify the session is cleared and the public homepage with the shortener form is shown. Do not browse elsewhere.'})


if __name__ == "__main__":
    testmu.run(test)