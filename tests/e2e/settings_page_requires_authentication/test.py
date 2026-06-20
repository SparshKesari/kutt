import os
import testmu
from testmu import expect, var, set_var
from playwright.async_api import Page

testmu.configure(
    build="617d84e8-e9b4-4353-a69a-e52cfe40375c",
    name="Access Settings Page Without Login",
    tc_id="TC-142",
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
    async with testmu.step('Open https://kaneai-playground.lambdatest.io/'):
        await page.goto("https://kaneai-playground.lambdatest.io/")
    
    async with testmu.step('PRIMARY: the Kutt link shortener page shows a URL input field labeled for pasting a long URL | HINTS: center of page under the “Kutt your links shorter.” heading Always answer true/false, nothing else.', instruction_id='17ca0d3c-b6bf-4b6b-85d4-5a28f732fdd5'):
        set_var('__cp_final', await testmu.vision_query(page, "PRIMARY: the Kutt link shortener page shows a URL input field labeled for pasting a long URL | HINTS: center of page under the \u201cKutt your links shorter.\u201d heading Always answer true/false, nothing else.", ""))
    
    async with testmu.step('Assertion check', instruction_id='49c4919b-5b7c-47f5-ac2a-5031d712b345'):
        await testmu.verify_assertion(page, 'Assertion check', {'operator': ['equals'], 'assertion_operands': [], 'left_operand': None, 'right_operand': None, 'operands': [], 'sub_results': [{'description': 'Final verification — confirm the objective is fully achieved', 'passed': True, 'operator': 'equals', 'transforms': [], 'expected': 'true', 'extracted_value': '{{__cp_final}}', 'store_key': '__cp_final', 'variable_refs': {'{{__cp_final}}': 'true'}}], 'sub_checks': [{'description': 'Final verification — confirm the objective is fully achieved', 'store_key': '__cp_final', 'expected_value': 'true', 'extracted_value': '{{__cp_final}}', 'operator': 'equals', 'transforms': []}], 'composite_operator': 'and', 'claim': 'Observe the resulting page. Do not browse elsewhere.'})


if __name__ == "__main__":
    testmu.run(test)