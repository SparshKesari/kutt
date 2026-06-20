import os
import testmu
from testmu import expect, var, set_var
from playwright.async_api import Page

testmu.configure(
    build="92440a40-760b-4c0d-904e-eab05c70a1b8",
    name="Web || sparshktestmuai || TC-147",
    tc_id="TC-147",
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
    async with testmu.step('Navigate to https://kutt.to/', instruction_id='4ea159b4-eaf5-4a05-81b1-f9636c04ab71'):
        await page.goto("https://kutt.to/")
    
    async with testmu.step('Waiting briefly for the homepage to finish loading', instruction_id='856622d3-aed4-4bb8-b2c1-acd48cdf55df'):
        await page.wait_for_timeout(1000)
    
    async with testmu.step('Waiting briefly for the homepage to be fully loaded', instruction_id='7dcba5f8-a9bf-4bd1-afbe-d1cf1914d828'):
        await page.wait_for_timeout(500)
    
    async with testmu.step('PRIMARY: the Kutt homepage hero headline (“Kutt your links shorter.”) is visible | HINTS: top-center of the page Always answer true/false, nothing else.', instruction_id='868d689b-9ab8-46c6-a22c-a06053e33c1c'):
        set_var('__cp_final', await testmu.vision_query(page, "PRIMARY: the Kutt homepage hero headline (\u201cKutt your links shorter.\u201d) is visible | HINTS: top-center of the page Always answer true/false, nothing else.", ""))
    
    async with testmu.step('Assertion check', instruction_id='e5c19cf4-415a-4a56-87e0-f31fa4a5f50f'):
        await testmu.verify_assertion(page, 'Assertion check', {'operator': ['equals'], 'assertion_operands': [], 'left_operand': None, 'right_operand': None, 'operands': [], 'sub_results': [{'description': 'Final verification — confirm the objective is fully achieved', 'passed': True, 'operator': 'equals', 'transforms': [], 'expected': 'true', 'extracted_value': '{{__cp_final}}', 'store_key': '__cp_final', 'variable_refs': {'{{__cp_final}}': 'true'}}], 'sub_checks': [{'description': 'Final verification — confirm the objective is fully achieved', 'store_key': '__cp_final', 'expected_value': 'true', 'extracted_value': '{{__cp_final}}', 'operator': 'equals', 'transforms': []}], 'composite_operator': 'and', 'claim': 'Observe whether the homepage loads normally or redirects to /create-admin. Do not browse elsewhere.'})


if __name__ == "__main__":
    testmu.run(test)