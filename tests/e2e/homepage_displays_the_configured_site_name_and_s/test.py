import os
import testmu
from testmu import expect, var, set_var
from playwright.async_api import Page

testmu.configure(
    build="f8e5114b-f36c-47d6-90cd-79f7ca6f3820",
    name="Verify Kutt URL Shortener Interface",
    tc_id="TC-154",
    network=os.getenv("NETWORK", "false").lower() == "true",
    variables={"shortener_interface_and_kutt_branding_visible": "true", "__cp_final": "true"},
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
    async with testmu.step('Navigate to https://kutt.to/', instruction_id='3b6b284d-da16-4e46-8761-dbdee31272f1'):
        await page.goto("https://kutt.to/")
    
    async with testmu.step('Confirming the shortener interface is in view', instruction_id='26b78f84-e63d-4a1d-a5d8-6940deeee6f3'):
        await page.wait_for_timeout(500)
    
    async with testmu.step('PRIMARY: whether BOTH (1) the Kutt branding/logo in the top header and (2) the main URL shortener input field with placeholder like "Paste your long URL" are visible on the page; answer true or false', instruction_id='41b9ebcd-1060-4750-a087-bbc079fa9000'):
        set_var('shortener_interface_and_kutt_branding_visible', await testmu.vision_query(page, "PRIMARY: whether BOTH (1) the Kutt branding/logo in the top header and (2) the main URL shortener input field with placeholder like \"Paste your long URL\" are visible on the page; answer true or false", ""))
    
    async with testmu.step('Assertion check', instruction_id='4b9ec1f2-b1e3-4739-9e61-c6864634774c'):
        await testmu.verify_assertion(page, 'Assertion check', {'operator': ['equals'], 'assertion_operands': [], 'left_operand': None, 'right_operand': None, 'operands': [], 'sub_results': [{'description': 'Page shows the shortener interface and Kutt branding', 'passed': True, 'operator': 'equals', 'transforms': ['strip', 'lowercase'], 'expected': 'true', 'extracted_value': '{{shortener_interface_and_kutt_branding_visible}}', 'store_key': 'shortener_interface_and_kutt_branding_visible', 'variable_refs': {'{{shortener_interface_and_kutt_branding_visible}}': 'true'}}], 'sub_checks': [{'description': 'Page shows the shortener interface and Kutt branding', 'store_key': 'shortener_interface_and_kutt_branding_visible', 'expected_value': 'true', 'extracted_value': '{{shortener_interface_and_kutt_branding_visible}}', 'operator': 'equals', 'transforms': ['strip', 'lowercase']}], 'composite_operator': 'and', 'claim': 'Confirm the page renders the shortener interface and the Kutt branding.'})
    
    async with testmu.step('PRIMARY: a URL shortener input box is visible with placeholder text for pasting a long URL | HINTS: centered near the top under the main headline Always answer true/false, nothing else.', instruction_id='5f0f111d-2432-486d-bf19-f2ce7328172e'):
        set_var('__cp_final', await testmu.vision_query(page, "PRIMARY: a URL shortener input box is visible with placeholder text for pasting a long URL | HINTS: centered near the top under the main headline Always answer true/false, nothing else.", ""))
    
    async with testmu.step('Assertion check', instruction_id='efc47195-fd80-4e3f-9071-e79dee4b8a99'):
        await testmu.verify_assertion(page, 'Assertion check', {'operator': ['equals'], 'assertion_operands': [], 'left_operand': None, 'right_operand': None, 'operands': [], 'sub_results': [{'description': 'Final verification — confirm the objective is fully achieved', 'passed': True, 'operator': 'equals', 'transforms': [], 'expected': 'true', 'extracted_value': '{{__cp_final}}', 'store_key': '__cp_final', 'variable_refs': {'{{__cp_final}}': 'true'}}], 'sub_checks': [{'description': 'Final verification — confirm the objective is fully achieved', 'store_key': '__cp_final', 'expected_value': 'true', 'extracted_value': '{{__cp_final}}', 'operator': 'equals', 'transforms': []}], 'composite_operator': 'and', 'claim': 'Confirm the page renders the shortener interface and the Kutt branding. Do not browse elsewhere.'})


if __name__ == "__main__":
    testmu.run(test)