import os
import testmu
from testmu import expect, var, set_var
from playwright.async_api import Page

testmu.configure(
    build="bfbe6f25-299f-49c3-8d95-9d27feaf71ba",
    name="Web || sparshktestmuai || TC-195",
    tc_id="TC-195",
    network=os.getenv("NETWORK", "false").lower() == "true",
    variables={"terms_page_content_rendered": "true", "__cp_final": "true"},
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
    async with testmu.step('Navigate to https://kutt.to/terms', instruction_id='6d3337e2-1d82-4012-bc20-9f6d66b5cb57'):
        await page.goto("https://kutt.to/terms")
    
    async with testmu.step('Waiting for terms content to finish rendering', instruction_id='52b595cd-04d3-4c4a-86d0-04aff555e6fd'):
        await page.wait_for_timeout(1500)
    
    async with testmu.step('Waiting briefly to ensure the terms content is fully rendered', instruction_id='832eef3b-36ef-4511-bf87-1f2397ffdca3'):
        await page.wait_for_timeout(500)
    
    async with testmu.step('PRIMARY: Is the Terms of Service page content rendered/visible on the page (e.g., the heading "kutt.to Terms of Service" and the terms paragraphs are visible)? Answer true or false.', instruction_id='c57fe546-6199-4d18-af82-812c2ed76b86'):
        set_var('terms_page_content_rendered', await testmu.vision_query(page, "PRIMARY: Is the Terms of Service page content rendered/visible on the page (e.g., the heading \"kutt.to Terms of Service\" and the terms paragraphs are visible)? Answer true or false.", ""))
    
    async with testmu.step('Assertion check', instruction_id='bcb4e8a0-58c2-4c93-8f68-e9dc0f4efbb8'):
        await testmu.verify_assertion(page, 'Assertion check', {'operator': ['equals'], 'assertion_operands': [], 'left_operand': None, 'right_operand': None, 'operands': [], 'sub_results': [{'description': 'Terms page content is rendered/visible on the page', 'passed': True, 'operator': 'equals', 'transforms': ['strip', 'lowercase'], 'expected': 'true', 'extracted_value': '{{terms_page_content_rendered}}', 'store_key': 'terms_page_content_rendered', 'variable_refs': {'{{terms_page_content_rendered}}': 'true'}}], 'sub_checks': [{'description': 'Terms page content is rendered/visible on the page', 'store_key': 'terms_page_content_rendered', 'expected_value': 'true', 'extracted_value': '{{terms_page_content_rendered}}', 'operator': 'equals', 'transforms': ['strip', 'lowercase']}], 'composite_operator': 'and', 'claim': 'Verify the terms page content is rendered.'})
    
    async with testmu.step('PRIMARY: the "Terms of Service" page heading is visible | HINTS: centered near the top of the main content Always answer true/false, nothing else.', instruction_id='76b16e98-a6da-43d8-903c-aafe86c77b3a'):
        set_var('__cp_final', await testmu.vision_query(page, "PRIMARY: the \"Terms of Service\" page heading is visible | HINTS: centered near the top of the main content Always answer true/false, nothing else.", ""))
    
    async with testmu.step('Assertion check', instruction_id='117117ea-a77f-4b36-a9fd-703bc277c80c'):
        await testmu.verify_assertion(page, 'Assertion check', {'operator': ['equals'], 'assertion_operands': [], 'left_operand': None, 'right_operand': None, 'operands': [], 'sub_results': [{'description': 'Final verification — confirm the objective is fully achieved', 'passed': True, 'operator': 'equals', 'transforms': [], 'expected': 'true', 'extracted_value': '{{__cp_final}}', 'store_key': '__cp_final', 'variable_refs': {'{{__cp_final}}': 'true'}}], 'sub_checks': [{'description': 'Final verification — confirm the objective is fully achieved', 'store_key': '__cp_final', 'expected_value': 'true', 'extracted_value': '{{__cp_final}}', 'operator': 'equals', 'transforms': []}], 'composite_operator': 'and', 'claim': 'Verify the terms page content is rendered. Do not browse elsewhere.'})


if __name__ == "__main__":
    testmu.run(test)