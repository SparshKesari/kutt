import os
import testmu
from testmu import expect, var, set_var
from playwright.async_api import Page

testmu.configure(
    build="497deaee-0737-43bc-b94d-78e3eae29218",
    name="Web || sparshktestmuai || TC-194",
    tc_id="TC-194",
    network=os.getenv("NETWORK", "false").lower() == "true",
    variables={"not_found_page_rendered": "true", "__cp_final": "true"},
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
    async with testmu.step('Navigate to https://kutt.to/this-link-definitely-does-not-exist-xyz123', instruction_id='c7a856fb-4491-4aa2-bf19-cd51b27b9b36'):
        await page.goto("https://kutt.to/this-link-definitely-does-not-exist-xyz123")
    
    async with testmu.step("PRIMARY: is the 404 not-found page rendered? Answer true if the page shows a 404 message such as '404 | Link could not be found.'; otherwise false. | HINTS: center of page, main heading area", instruction_id='7d857c0b-33ed-405b-bb68-310aad13ff03'):
        set_var('not_found_page_rendered', await testmu.vision_query(page, "PRIMARY: is the 404 not-found page rendered? Answer true if the page shows a 404 message such as '404 | Link could not be found.'; otherwise false. | HINTS: center of page, main heading area", ""))
    
    async with testmu.step('Assertion check', instruction_id='601981e0-7025-48e8-b62b-4d05fcdea5ae'):
        await testmu.verify_assertion(page, 'Assertion check', {'operator': ['equals'], 'assertion_operands': [], 'left_operand': None, 'right_operand': None, 'operands': [], 'sub_results': [{'description': '404 not-found page is rendered', 'passed': True, 'operator': 'equals', 'transforms': [], 'expected': 'true', 'extracted_value': '{{not_found_page_rendered}}', 'store_key': 'not_found_page_rendered', 'variable_refs': {'{{not_found_page_rendered}}': 'true'}}], 'sub_checks': [{'description': '404 not-found page is rendered', 'store_key': 'not_found_page_rendered', 'expected_value': 'true', 'extracted_value': '{{not_found_page_rendered}}', 'operator': 'equals', 'transforms': []}], 'composite_operator': 'and', 'claim': 'Verify the 404 not-found page is rendered.'})
    
    async with testmu.step('PRIMARY: a 404 not-found message is visible | HINTS: centered in the main page content Always answer true/false, nothing else.', instruction_id='37cd88ee-8116-4bfa-a527-acedf1ac5a5b'):
        set_var('__cp_final', await testmu.vision_query(page, "PRIMARY: a 404 not-found message is visible | HINTS: centered in the main page content Always answer true/false, nothing else.", ""))
    
    async with testmu.step('Assertion check', instruction_id='9a3841d4-017e-4d11-8f51-bdea14d8adbb'):
        await testmu.verify_assertion(page, 'Assertion check', {'operator': ['equals'], 'assertion_operands': [], 'left_operand': None, 'right_operand': None, 'operands': [], 'sub_results': [{'description': 'Final verification — confirm the objective is fully achieved', 'passed': True, 'operator': 'equals', 'transforms': ['strip', 'lowercase'], 'expected': 'true', 'extracted_value': '{{__cp_final}}', 'store_key': '__cp_final', 'variable_refs': {'{{__cp_final}}': 'true'}}], 'sub_checks': [{'description': 'Final verification — confirm the objective is fully achieved', 'store_key': '__cp_final', 'expected_value': 'true', 'extracted_value': '{{__cp_final}}', 'operator': 'equals', 'transforms': ['strip', 'lowercase']}], 'composite_operator': 'and', 'claim': 'Verify the 404 not-found page is rendered. Do not browse elsewhere.'})


if __name__ == "__main__":
    testmu.run(test)