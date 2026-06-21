import os
import testmu
from testmu import expect, var, set_var
from playwright.async_api import Page

testmu.configure(
    build="b556fdd3-8b40-4a31-ae32-3f181b2bc055",
    name="Web || sparshktestmuai || TC-209",
    tc_id="TC-209",
    network=os.getenv("NETWORK", "false").lower() == "true",
    variables={"page_shows_404_or_not_found": "true", "__cp_final": "true"},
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
    async with testmu.step('Navigate to https://kutt.to/this-page-does-not-exist-xyz', instruction_id='5e898e4d-13a3-4d6f-b75d-556856bd5b4f'):
        await page.goto("https://kutt.to/this-page-does-not-exist-xyz")
    
    async with testmu.step('Waiting for the page to finish loading', instruction_id='56762820-e7c9-4728-9aae-7f72c8239036'):
        await page.wait_for_timeout(1000)
    
    async with testmu.step('Waiting briefly for the 404 page to finish loading', instruction_id='670a4836-9d4a-4160-a039-21ee8ee6a2da'):
        await page.wait_for_timeout(500)
    
    async with testmu.step('PRIMARY: is a 404/not-found state shown on the page (e.g., text containing "404" or "not found")? Return only true or false. | HINTS: main centered heading/message', instruction_id='4fe79fb8-1558-4856-aa43-d62167c3d06a'):
        set_var('page_shows_404_or_not_found', await testmu.vision_query(page, "PRIMARY: is a 404/not-found state shown on the page (e.g., text containing \"404\" or \"not found\")? Return only true or false. | HINTS: main centered heading/message", ""))
    
    async with testmu.step('Assertion check', instruction_id='16a7673b-42f5-49cb-a941-42bf80046d4e'):
        await testmu.verify_assertion(page, 'Assertion check', {'operator': ['equals'], 'assertion_operands': [], 'left_operand': None, 'right_operand': None, 'operands': [], 'sub_results': [{'description': 'Page shows a 404/not-found state (text contains 404 or not found)', 'passed': True, 'operator': 'equals', 'transforms': [], 'expected': 'true', 'extracted_value': '{{page_shows_404_or_not_found}}', 'store_key': 'page_shows_404_or_not_found', 'variable_refs': {'{{page_shows_404_or_not_found}}': 'true'}}], 'sub_checks': [{'description': 'Page shows a 404/not-found state (text contains 404 or not found)', 'store_key': 'page_shows_404_or_not_found', 'expected_value': 'true', 'extracted_value': '{{page_shows_404_or_not_found}}', 'operator': 'equals', 'transforms': []}], 'composite_operator': 'and', 'claim': 'Assert the page indicates the resource was not found (the 404/not-found state is shown, e.g. text containing "404" or "not found").'})
    
    async with testmu.step('PRIMARY: a “404” not-found message is visible | HINTS: centered main content area Always answer true/false, nothing else.', instruction_id='bb49bbb6-848a-43e5-b950-f053519b0bdf'):
        set_var('__cp_final', await testmu.vision_query(page, "PRIMARY: a \u201c404\u201d not-found message is visible | HINTS: centered main content area Always answer true/false, nothing else.", ""))
    
    async with testmu.step('Assertion check', instruction_id='bb8d241f-4a68-447c-8a60-28189f8bee16'):
        await testmu.verify_assertion(page, 'Assertion check', {'operator': ['equals'], 'assertion_operands': [], 'left_operand': None, 'right_operand': None, 'operands': [], 'sub_results': [{'description': 'Final verification — confirm the objective is fully achieved', 'passed': True, 'operator': 'equals', 'transforms': [], 'expected': 'true', 'extracted_value': '{{__cp_final}}', 'store_key': '__cp_final', 'variable_refs': {'{{__cp_final}}': 'true'}}], 'sub_checks': [{'description': 'Final verification — confirm the objective is fully achieved', 'store_key': '__cp_final', 'expected_value': 'true', 'extracted_value': '{{__cp_final}}', 'operator': 'equals', 'transforms': []}], 'composite_operator': 'and', 'claim': 'Wait for the page to load.\nAssert the page indicates the resource was not found (the 404/not-found state is shown, e.g. text containing "404" or "not found").\nDo not browse elsewhere.'})


if __name__ == "__main__":
    testmu.run(test)