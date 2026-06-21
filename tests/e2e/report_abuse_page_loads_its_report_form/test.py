import os
import testmu
from testmu import expect, var, set_var
from playwright.async_api import Page

testmu.configure(
    build="fb2a4f8b-d2dd-4a21-b721-3961457ebb9f",
    name="Web || sparshktestmuai || TC-211",
    tc_id="TC-211",
    network=os.getenv("NETWORK", "false").lower() == "true",
    variables={"report_form_with_url_input_present": "true", "__cp_final": "true"},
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
    async with testmu.step('Navigate to https://kutt.to', instruction_id='935ba9d6-5751-4048-895a-ff1d4db119ad'):
        await page.goto("https://kutt.to")
    
    async with testmu.step('Clicking the Report link in the header', instruction_id='6cc4f6b0-ae90-46a8-8056-9703ba77ea4a'):
        _loc_1 = page.locator("internal:role=link[name=\"Report\"s]")
        
        await _loc_1.click()
    
    async with testmu.step('PRIMARY: Whether a report form is present on the kutt.to/report page with an input field to enter a URL/link to report; answer true or false | HINTS: center of page under heading "Report abuse."; look for label "URL containing malware/scam:" and its textbox', instruction_id='5a04670f-4e66-4796-a5ef-9af1962c536e'):
        set_var('report_form_with_url_input_present', await testmu.vision_query(page, "PRIMARY: Whether a report form is present on the kutt.to/report page with an input field to enter a URL/link to report; answer true or false | HINTS: center of page under heading \"Report abuse.\"; look for label \"URL containing malware/scam:\" and its textbox", ""))
    
    async with testmu.step('Assertion check', instruction_id='40f91ff4-0837-4596-9549-c6a4e760b62a'):
        await testmu.verify_assertion(page, 'Assertion check', {'operator': ['equals'], 'assertion_operands': [], 'left_operand': None, 'right_operand': None, 'operands': [], 'sub_results': [{'description': 'Report page shows a report form with an input field to enter a URL/link to report', 'passed': True, 'operator': 'equals', 'transforms': [], 'expected': 'true', 'extracted_value': '{{report_form_with_url_input_present}}', 'store_key': 'report_form_with_url_input_present', 'variable_refs': {'{{report_form_with_url_input_present}}': 'true'}}], 'sub_checks': [{'description': 'Report page shows a report form with an input field to enter a URL/link to report', 'store_key': 'report_form_with_url_input_present', 'expected_value': 'true', 'extracted_value': '{{report_form_with_url_input_present}}', 'operator': 'equals', 'transforms': []}], 'composite_operator': 'and', 'claim': 'Assert the report form is present on the report page with an input to enter a URL/link to report.'})
    
    async with testmu.step('PRIMARY: a report form URL input field is visible | HINTS: under the “Report abuse.” heading Always answer true/false, nothing else.', instruction_id='081bcea2-3645-4a2c-933f-9223730c634f'):
        set_var('__cp_final', await testmu.vision_query(page, "PRIMARY: a report form URL input field is visible | HINTS: under the \u201cReport abuse.\u201d heading Always answer true/false, nothing else.", ""))
    
    async with testmu.step('Assertion check', instruction_id='e0e81953-88fe-411f-9cee-a4b5c18a36aa'):
        await testmu.verify_assertion(page, 'Assertion check', {'operator': ['equals'], 'assertion_operands': [], 'left_operand': None, 'right_operand': None, 'operands': [], 'sub_results': [{'description': 'Final verification — confirm the objective is fully achieved', 'passed': True, 'operator': 'equals', 'transforms': [], 'expected': 'true', 'extracted_value': '{{__cp_final}}', 'store_key': '__cp_final', 'variable_refs': {'{{__cp_final}}': 'true'}}], 'sub_checks': [{'description': 'Final verification — confirm the objective is fully achieved', 'store_key': '__cp_final', 'expected_value': 'true', 'extracted_value': '{{__cp_final}}', 'operator': 'equals', 'transforms': []}], 'composite_operator': 'and', 'claim': 'From https://kutt.to, click the "Report" link (href https://kutt.to/report).\nOn the report page, assert the report form is present with an input to enter a URL/link to report.\nDo not browse elsewhere.'})


if __name__ == "__main__":
    testmu.run(test)