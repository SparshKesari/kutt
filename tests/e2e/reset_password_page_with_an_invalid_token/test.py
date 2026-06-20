import os
import testmu
from testmu import expect, var, set_var
from playwright.async_api import Page

testmu.configure(
    build="3737fce7-8f89-46a6-9209-a3fdb57afe5b",
    name="Web || sparshktestmuai || TC-153",
    tc_id="TC-153",
    network=os.getenv("NETWORK", "false").lower() == "true",
    variables={"__cp_final": "true"},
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
    async with testmu.step('Navigate to https://kutt.to/reset-password/invalidtoken123', instruction_id='5aba701b-5250-400d-ad46-8064c05e50b9'):
        await page.goto("https://kutt.to/reset-password/invalidtoken123")
    
    async with testmu.step('Pausing to confirm page content is stable', instruction_id='d72016a0-cd97-41fd-89d1-1436e942647b'):
        await page.wait_for_timeout(500)
    
    async with testmu.step('PRIMARY: an error message stating the password token is invalid is visible | HINTS: centered near the top of the page Always answer true/false, nothing else.', instruction_id='cc78ad87-274e-4cae-9e43-62fbe7d42363'):
        set_var('__cp_final', await testmu.vision_query(page, "PRIMARY: an error message stating the password token is invalid is visible | HINTS: centered near the top of the page Always answer true/false, nothing else.", ""))
    
    async with testmu.step('Assertion check', instruction_id='d5858311-aefe-4074-8827-f9bf34967f3c'):
        await testmu.verify_assertion(page, 'Assertion check', {'operator': ['equals'], 'assertion_operands': [], 'left_operand': None, 'right_operand': None, 'operands': [], 'sub_results': [{'description': 'Final verification — confirm the objective is fully achieved', 'passed': True, 'operator': 'equals', 'transforms': ['strip', 'lowercase'], 'expected': 'true', 'extracted_value': '{{__cp_final}}', 'store_key': '__cp_final', 'variable_refs': {'{{__cp_final}}': 'true'}}], 'sub_checks': [{'description': 'Final verification — confirm the objective is fully achieved', 'store_key': '__cp_final', 'expected_value': 'true', 'extracted_value': '{{__cp_final}}', 'operator': 'equals', 'transforms': ['strip', 'lowercase']}], 'composite_operator': 'and', 'claim': 'Observe the resulting page. Do not browse elsewhere.'})


if __name__ == "__main__":
    testmu.run(test)