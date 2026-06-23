import os
import testmu
from testmu import expect, var, set_var
from playwright.async_api import Page

testmu.configure(
    build="8446cb9e-f236-4b7b-98f9-743385b8f176",
    name="Web || sparshktestmuai || TC-408",
    tc_id="TC-408",
    network=os.getenv("NETWORK", "false").lower() == "true",
    variables={"__cp_final": "true"},
    global_variables=[{"id": 0, "name": "email", "value": "priya.nelsonwick.269ab5b9@example.com", "session_value": "priya.nelsonwick.269ab5b9@example.com", "is_persist": False, "environment_id": 0, "environment_name": "No Env"}, {"id": 0, "name": "name", "value": "Priya Nelsonwick", "session_value": "Priya Nelsonwick", "is_persist": False, "environment_id": 0, "environment_name": "No Env"}, {"id": 0, "name": "url", "value": "https://www.example-testsite.org/demo/page?ref=qa&session=42", "session_value": "https://www.example-testsite.org/demo/page?ref=qa&session=42", "is_persist": False, "environment_id": 0, "environment_name": "No Env"}],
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
    async with testmu.step('Typing the long URL into the URL input field', instruction_id='19dfd728-5029-466e-ac58-8f443aa0e7c0'):
        await page.goto("https://kutt.to/")
    
    async with testmu.step('Waiting briefly on the shortener home page to confirm the URL field is empty', instruction_id='fb3c114c-908a-495b-bffd-637bdaa55228'):
        await page.wait_for_timeout(500)
    
    async with testmu.step('PRIMARY: shortener form submit button (paper-plane/arrow icon) to the right of the long URL textbox; role=button | HINTS: right end inside the large rounded input under the heading "Kutt your links shorter."', instruction_id='4a6bf938-86da-48d7-ba35-a922d4f63312'):
        coords = await testmu.get_vision_coordinates(page, 'PRIMARY: shortener form submit button (paper-plane/arrow icon) to the right of the long URL textbox; role=button | HINTS: right end inside the large rounded input under the heading "Kutt your links shorter."', "click", 1284, 262)
        await page.mouse.click(coords['x'], coords['y'])
        
    
    async with testmu.step('PRIMARY: the validation message "Target is missing." is visible under the URL input field Always answer true/false, nothing else.', instruction_id='e6ad1f3e-e05a-4b90-a13a-1386d8a5640e'):
        set_var('__cp_final', await testmu.vision_query(page, "PRIMARY: the validation message \"Target is missing.\" is visible under the URL input field Always answer true/false, nothing else.", ""))
    
    async with testmu.step('Assertion check', instruction_id='c36225e5-433f-4d8d-843a-6b1ea36ee7be'):
        await testmu.verify_assertion(page, 'Assertion check', {'operator': ['equals'], 'assertion_operands': [], 'left_operand': None, 'right_operand': None, 'operands': [], 'sub_results': [{'description': 'Final verification — confirm the objective is fully achieved', 'passed': True, 'operator': 'equals', 'transforms': [], 'expected': 'true', 'extracted_value': '{{__cp_final}}', 'store_key': '__cp_final', 'variable_refs': {'{{__cp_final}}': 'true'}}], 'sub_checks': [{'description': 'Final verification — confirm the objective is fully achieved', 'store_key': '__cp_final', 'expected_value': 'true', 'extracted_value': '{{__cp_final}}', 'operator': 'equals', 'transforms': []}], 'composite_operator': 'and', 'claim': "Leave the 'target' input field completely empty.\nSubmit the shortener form by clicking the submit button.\nDo not browse elsewhere."})


if __name__ == "__main__":
    testmu.run(test)