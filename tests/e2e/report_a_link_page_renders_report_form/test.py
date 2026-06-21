import os
import testmu
from testmu import expect, var, set_var
from playwright.async_api import Page

testmu.configure(
    build="18848543-d6e3-4fc5-9e11-8fc4b1c0d455",
    name="Web || sparshktestmuai || TC-189",
    tc_id="TC-189",
    network=os.getenv("NETWORK", "false").lower() == "true",
    variables={"report_page_has_submit_link_form": "true", "__cp_final": "true"},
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
    async with testmu.step('Navigate to https://kutt.to/report', instruction_id='86ef79bc-3767-4aae-bba8-9fc653ab2563'):
        await page.goto("https://kutt.to/report")
    
    async with testmu.step('Waiting briefly while staying on the report page', instruction_id='8282e6f9-5a26-485b-9a33-f030f962d7fa'):
        await page.wait_for_timeout(1000)
    
    async with testmu.step('PRIMARY: Is the report page rendered with a visible form for submitting a link to report (specifically, an input labeled "URL containing malware/scam:" and a "Send report" button)? Answer true or false.', instruction_id='27766950-6872-4de2-8053-5b6a2f667df6'):
        set_var('report_page_has_submit_link_form', await testmu.vision_query(page, "PRIMARY: Is the report page rendered with a visible form for submitting a link to report (specifically, an input labeled \"URL containing malware/scam:\" and a \"Send report\" button)? Answer true or false.", ""))
    
    async with testmu.step('Assertion check', instruction_id='c9d1a9cf-934a-440b-927b-451acd2be6d0'):
        await testmu.verify_assertion(page, 'Assertion check', {'operator': ['equals'], 'assertion_operands': [], 'left_operand': None, 'right_operand': None, 'operands': [], 'sub_results': [{'description': 'Report page is rendered and a form for submitting a link to report is present/visible', 'passed': True, 'operator': 'equals', 'transforms': [], 'expected': 'true', 'extracted_value': '{{report_page_has_submit_link_form}}', 'store_key': 'report_page_has_submit_link_form', 'variable_refs': {'{{report_page_has_submit_link_form}}': 'true'}}], 'sub_checks': [{'description': 'Report page is rendered and a form for submitting a link to report is present/visible', 'store_key': 'report_page_has_submit_link_form', 'expected_value': 'true', 'extracted_value': '{{report_page_has_submit_link_form}}', 'operator': 'equals', 'transforms': []}], 'composite_operator': 'and', 'claim': 'Verify the report page renders with a form for submitting a link to report.'})
    
    async with testmu.step('PRIMARY: a report abuse form with a URL input field is visible | HINTS: center of page under "Report abuse" Always answer true/false, nothing else.', instruction_id='f8f06345-f0ef-4a2e-a2c3-aaabc671e08c'):
        set_var('__cp_final', await testmu.vision_query(page, "PRIMARY: a report abuse form with a URL input field is visible | HINTS: center of page under \"Report abuse\" Always answer true/false, nothing else.", ""))
    
    async with testmu.step('Assertion check', instruction_id='8ccaabf4-1f9a-4f98-99c4-f0b7e042279a'):
        await testmu.verify_assertion(page, 'Assertion check', {'operator': ['equals'], 'assertion_operands': [], 'left_operand': None, 'right_operand': None, 'operands': [], 'sub_results': [{'description': 'Final verification — confirm the objective is fully achieved', 'passed': True, 'operator': 'equals', 'transforms': ['strip', 'lowercase'], 'expected': 'true', 'extracted_value': '{{__cp_final}}', 'store_key': '__cp_final', 'variable_refs': {'{{__cp_final}}': 'true'}}], 'sub_checks': [{'description': 'Final verification — confirm the objective is fully achieved', 'store_key': '__cp_final', 'expected_value': 'true', 'extracted_value': '{{__cp_final}}', 'operator': 'equals', 'transforms': ['strip', 'lowercase']}], 'composite_operator': 'and', 'claim': 'Verify the report page renders with a form for submitting a link to report. Do not browse elsewhere.'})


if __name__ == "__main__":
    testmu.run(test)