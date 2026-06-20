import os
import testmu
from testmu import expect, var, set_var
from playwright.async_api import Page

testmu.configure(
    build="867ec908-dff5-4d2c-bb69-8a323fcd8dd7",
    name="Web || sparshktestmuai || TC-157",
    tc_id="TC-157",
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
    async with testmu.step('Navigate to https://kutt.to/api/health', instruction_id='f7e2186e-bdd4-4f36-afc9-4a42e6448b17'):
        await page.goto("https://kutt.to/api/health")
    
    async with testmu.step('PRIMARY: the response body displays the text "OK" | HINTS: top-left of the page Always answer true/false, nothing else.', instruction_id='de16c2a2-2932-460b-a803-ca8d116cb158'):
        set_var('__cp_final', await testmu.vision_query(page, "PRIMARY: the response body displays the text \"OK\" | HINTS: top-left of the page Always answer true/false, nothing else.", ""))
    
    async with testmu.step('Assertion check', instruction_id='e9571cdf-ad6a-4168-805a-39e47bbe2f98'):
        await testmu.verify_assertion(page, 'Assertion check', {'operator': ['equals'], 'assertion_operands': [], 'left_operand': None, 'right_operand': None, 'operands': [], 'sub_results': [{'description': 'Final verification — confirm the objective is fully achieved', 'passed': True, 'operator': 'equals', 'transforms': ['strip', 'lowercase'], 'expected': 'true', 'extracted_value': '{{__cp_final}}', 'store_key': '__cp_final', 'variable_refs': {'{{__cp_final}}': 'true'}}], 'sub_checks': [{'description': 'Final verification — confirm the objective is fully achieved', 'store_key': '__cp_final', 'expected_value': 'true', 'extracted_value': '{{__cp_final}}', 'operator': 'equals', 'transforms': ['strip', 'lowercase']}], 'composite_operator': 'and', 'claim': 'Observe the response body. Do not browse elsewhere.'})


if __name__ == "__main__":
    testmu.run(test)