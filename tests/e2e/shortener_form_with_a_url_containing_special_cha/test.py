import os
import testmu
from testmu import expect, var, set_var
from playwright.async_api import Page

testmu.configure(
    build="0e999a47-9f3e-420a-ba64-cf818f6677b6",
    name="Web || sparshktestmuai || TC-393",
    tc_id="TC-393",
    network=os.getenv("NETWORK", "false").lower() == "true",
    variables={"__cp_final": "true"},
    global_variables=[{"id": 0, "name": "email", "value": "delia.harmon.c176a617@example.com", "session_value": "delia.harmon.c176a617@example.com", "is_persist": False, "environment_id": 0, "environment_name": "No Env"}, {"id": 0, "name": "name", "value": "Delia Harmon", "session_value": "Delia Harmon", "is_persist": False, "environment_id": 0, "environment_name": "No Env"}, {"id": 0, "name": "url", "value": "https://www.example-testpage.com/demo/path?ref=qa&source=test", "session_value": "https://www.example-testpage.com/demo/path?ref=qa&source=test", "is_persist": False, "environment_id": 0, "environment_name": "No Env"}],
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
    async with testmu.step('Navigate to https://kutt.to/', instruction_id='b7eb5cdc-8aec-42de-a515-99b152b3b23a'):
        await page.goto("https://kutt.to/")
    
    async with testmu.step('Typing the target URL into the address field', instruction_id='a04e244d-d72d-45de-bde6-2bd83aa2111a'):
        element_0 = page.locator("internal:role=textbox[name=\"target\"i]")
        
        await element_0.click()
        await element_0.fill("https://www.example.com/path?query=hello%20world&foo=bar#section")
    
    async with testmu.step('Pressing the Enter key', instruction_id='0c6b77b5-8777-4345-bf1b-0305426acdb3'):
        await page.wait_for_timeout(500)
        await page.keyboard.press('Enter')
    
    async with testmu.step('PRIMARY: a shortened kutt.to link is displayed as the result | HINTS: centered near the top above the URL input field Always answer true/false, nothing else.', instruction_id='484e8341-f641-42d2-a769-f70affbe44d3'):
        set_var('__cp_final', await testmu.vision_query(page, "PRIMARY: a shortened kutt.to link is displayed as the result | HINTS: centered near the top above the URL input field Always answer true/false, nothing else.", ""))
    
    async with testmu.step('Assertion check', instruction_id='e9cbfe74-4415-4458-94b2-528aaa6938e3'):
        await testmu.verify_assertion(page, 'Assertion check', {'operator': ['equals'], 'assertion_operands': [], 'left_operand': None, 'right_operand': None, 'operands': [], 'sub_results': [{'description': 'Final verification — confirm the objective is fully achieved', 'passed': True, 'operator': 'equals', 'transforms': [], 'expected': 'true', 'extracted_value': '{{__cp_final}}', 'store_key': '__cp_final', 'variable_refs': {'{{__cp_final}}': 'true'}}], 'sub_checks': [{'description': 'Final verification — confirm the objective is fully achieved', 'store_key': '__cp_final', 'expected_value': 'true', 'extracted_value': '{{__cp_final}}', 'operator': 'equals', 'transforms': []}], 'composite_operator': 'and', 'claim': "In the shortener form, enter 'https://www.example.com/path?query=hello%20world&foo=bar#section' into the 'target' field and submit the form.\nDo not browse elsewhere."})


if __name__ == "__main__":
    testmu.run(test)