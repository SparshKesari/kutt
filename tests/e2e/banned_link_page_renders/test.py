import os
import testmu
from testmu import expect, var, set_var
from playwright.async_api import Page

testmu.configure(
    build="60713d9c-1716-41db-8b09-844a47417152",
    name="Verify Banned Notice Page",
    tc_id="TC-156",
    network=os.getenv("NETWORK", "false").lower() == "true",
    variables={"banned_notice_page_renders": "true", "__cp_final": "true"},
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
    async with testmu.step('Navigate to https://kutt.to/banned', instruction_id='62dbbe2a-572d-4c94-b71a-947a5a8f7b9c'):
        await page.goto("https://kutt.to/banned")
    
    async with testmu.step('PRIMARY: Is the banned notice page content visible (the message stating the link has been banned/removed because of malware or scam)? Answer true or false.', instruction_id='e9f964bd-d1df-4eb2-96e3-f3f12ebbfb0e'):
        set_var('banned_notice_page_renders', await testmu.vision_query(page, "PRIMARY: Is the banned notice page content visible (the message stating the link has been banned/removed because of malware or scam)? Answer true or false.", ""))
    
    async with testmu.step('Assertion check', instruction_id='1497cfbd-3f29-4371-8582-61c51424ccbe'):
        await testmu.verify_assertion(page, 'Assertion check', {'operator': ['equals'], 'assertion_operands': [], 'left_operand': None, 'right_operand': None, 'operands': [], 'sub_results': [{'description': 'banned notice page renders', 'passed': True, 'operator': 'equals', 'transforms': ['strip'], 'expected': 'true', 'extracted_value': '{{banned_notice_page_renders}}', 'store_key': 'banned_notice_page_renders', 'variable_refs': {'{{banned_notice_page_renders}}': 'true'}}], 'sub_checks': [{'description': 'banned notice page renders', 'store_key': 'banned_notice_page_renders', 'expected_value': 'true', 'extracted_value': '{{banned_notice_page_renders}}', 'operator': 'equals', 'transforms': ['strip']}], 'composite_operator': 'and', 'claim': 'Confirm the banned notice page renders'})
    
    async with testmu.step('PRIMARY: a notice stating the link has been banned and removed is visible | HINTS: centered message near the top of the page Always answer true/false, nothing else.', instruction_id='ed501708-d520-4d94-a0de-5812dd481f15'):
        set_var('__cp_final', await testmu.vision_query(page, "PRIMARY: a notice stating the link has been banned and removed is visible | HINTS: centered message near the top of the page Always answer true/false, nothing else.", ""))
    
    async with testmu.step('Assertion check', instruction_id='3c469b43-3aba-4544-a6a0-b345ded27218'):
        await testmu.verify_assertion(page, 'Assertion check', {'operator': ['equals'], 'assertion_operands': [], 'left_operand': None, 'right_operand': None, 'operands': [], 'sub_results': [{'description': 'Final verification — confirm the objective is fully achieved', 'passed': True, 'operator': 'equals', 'transforms': ['strip', 'lowercase'], 'expected': 'true', 'extracted_value': '{{__cp_final}}', 'store_key': '__cp_final', 'variable_refs': {'{{__cp_final}}': 'true'}}], 'sub_checks': [{'description': 'Final verification — confirm the objective is fully achieved', 'store_key': '__cp_final', 'expected_value': 'true', 'extracted_value': '{{__cp_final}}', 'operator': 'equals', 'transforms': ['strip', 'lowercase']}], 'composite_operator': 'and', 'claim': 'Confirm the banned notice page renders. Do not browse elsewhere.'})


if __name__ == "__main__":
    testmu.run(test)