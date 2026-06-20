import os
import testmu
from testmu import expect, var, set_var
from playwright.async_api import Page

testmu.configure(
    build="0b0ec7a2-7c98-4424-b738-8b9bd16e39cf",
    name="Verify Terms Page Rendering",
    tc_id="TC-155",
    network=os.getenv("NETWORK", "false").lower() == "true",
    variables={"terms_page_content_renders": "true", "__cp_final": "true"},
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
    async with testmu.step('Navigate to https://kutt.to/terms', instruction_id='048f0f47-0706-4547-8b13-b94d32ee4cd6'):
        await page.goto("https://kutt.to/terms")
    
    async with testmu.step('PRIMARY: Is the Terms page content rendered? Answer true if the page shows the heading "kutt.to Terms of Service" and readable terms text paragraphs below it; answer false otherwise.', instruction_id='f0bd1abb-5fe8-4531-b08f-9f17f3a1d695'):
        set_var('terms_page_content_renders', await testmu.vision_query(page, "PRIMARY: Is the Terms page content rendered? Answer true if the page shows the heading \"kutt.to Terms of Service\" and readable terms text paragraphs below it; answer false otherwise.", ""))
    
    async with testmu.step('Assertion check', instruction_id='1c34bbe5-4269-422f-88d1-e4457f443eb4'):
        await testmu.verify_assertion(page, 'Assertion check', {'operator': ['equals'], 'assertion_operands': [], 'left_operand': None, 'right_operand': None, 'operands': [], 'sub_results': [{'description': 'terms page content renders', 'passed': True, 'operator': 'equals', 'transforms': ['strip', 'lowercase'], 'expected': 'true', 'extracted_value': '{{terms_page_content_renders}}', 'store_key': 'terms_page_content_renders', 'variable_refs': {'{{terms_page_content_renders}}': 'true'}}], 'sub_checks': [{'description': 'terms page content renders', 'store_key': 'terms_page_content_renders', 'expected_value': 'true', 'extracted_value': '{{terms_page_content_renders}}', 'operator': 'equals', 'transforms': ['strip', 'lowercase']}], 'composite_operator': 'and', 'claim': 'Confirm the terms page content renders'})
    
    async with testmu.step('PRIMARY: the "Terms of Service" page heading is visible | HINTS: centered near the top of the main content Always answer true/false, nothing else.', instruction_id='18ebc857-078f-4261-ba4f-1e042b7f86a7'):
        set_var('__cp_final', await testmu.vision_query(page, "PRIMARY: the \"Terms of Service\" page heading is visible | HINTS: centered near the top of the main content Always answer true/false, nothing else.", ""))
    
    async with testmu.step('Assertion check', instruction_id='98d94b6f-0bae-4ce5-a2be-39d8f98a0ffb'):
        await testmu.verify_assertion(page, 'Assertion check', {'operator': ['equals'], 'assertion_operands': [], 'left_operand': None, 'right_operand': None, 'operands': [], 'sub_results': [{'description': 'Final verification — confirm the objective is fully achieved', 'passed': True, 'operator': 'equals', 'transforms': [], 'expected': 'true', 'extracted_value': '{{__cp_final}}', 'store_key': '__cp_final', 'variable_refs': {'{{__cp_final}}': 'true'}}], 'sub_checks': [{'description': 'Final verification — confirm the objective is fully achieved', 'store_key': '__cp_final', 'expected_value': 'true', 'extracted_value': '{{__cp_final}}', 'operator': 'equals', 'transforms': []}], 'composite_operator': 'and', 'claim': 'Confirm the terms page content renders. Do not browse elsewhere.'})


if __name__ == "__main__":
    testmu.run(test)