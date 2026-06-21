import os
import testmu
from testmu import expect, var, set_var
from playwright.async_api import Page

testmu.configure(
    build="26841d09-e3fd-4e17-8088-ace3121e2763",
    name="Web || sparshktestmuai || TC-206",
    tc_id="TC-206",
    network=os.getenv("NETWORK", "false").lower() == "true",
    variables={"validation_error_message_shown": "true", "no_kutt_to_short_link_generated": "true", "__cp_final": "true"},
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
    async with testmu.step('Navigate to https://kutt.to', instruction_id='075d3fa1-9109-4d84-bbf3-39802646769a'):
        await page.goto("https://kutt.to")
    
    async with testmu.step('Typing an invalid URL into the target field', instruction_id='bd48ca91-9e19-46ed-88a2-a9dc230e0027'):
        element_0 = page.locator("internal:role=textbox[name=\"target\"i]")
        
        await element_0.click()
        await element_0.fill("not-a-valid-url")
    
    async with testmu.step('Press Enter', instruction_id='5c1c101a-58d4-43b9-bc2d-1a26e2dc0085'):
        await page.wait_for_timeout(500)
        await page.keyboard.press('Enter')
    
    async with testmu.step('PRIMARY: is a validation error message shown on the shortener form with text containing "valid" or "URL"? Answer true or false | HINTS: below the target URL input field, in red text', instruction_id='a58d5fec-142f-48dc-90d6-e309a74e9c9d'):
        set_var('validation_error_message_shown', await testmu.vision_query(page, "PRIMARY: is a validation error message shown on the shortener form with text containing \"valid\" or \"URL\"? Answer true or false | HINTS: below the target URL input field, in red text", ""))
    
    async with testmu.step('PRIMARY: is no kutt.to/ short link generated or displayed on the page? Answer true or false | HINTS: check below/near the target URL input field where results would appear', instruction_id='0dc19bd2-ce76-47ce-a743-3b524330ef21'):
        set_var('no_kutt_to_short_link_generated', await testmu.vision_query(page, "PRIMARY: is no kutt.to/ short link generated or displayed on the page? Answer true or false | HINTS: check below/near the target URL input field where results would appear", ""))
    
    async with testmu.step('Assertion check', instruction_id='394c5f0a-5ea2-48ef-8bf0-d7fde26bee3e'):
        await testmu.verify_assertion(page, 'Assertion check', {'operator': ['equals'], 'assertion_operands': [], 'left_operand': None, 'right_operand': None, 'operands': [], 'sub_results': [{'description': 'A validation error message is shown on the form with text containing valid or URL', 'passed': True, 'operator': 'equals', 'transforms': ['strip', 'lowercase'], 'expected': 'true', 'extracted_value': '{{validation_error_message_shown}}', 'store_key': 'validation_error_message_shown', 'variable_refs': {'{{validation_error_message_shown}}': 'true'}}, {'description': 'No kutt.to/ short link is generated or displayed on the page', 'passed': True, 'operator': 'equals', 'transforms': [], 'expected': 'true', 'extracted_value': '{{no_kutt_to_short_link_generated}}', 'store_key': 'no_kutt_to_short_link_generated', 'variable_refs': {'{{no_kutt_to_short_link_generated}}': 'true'}}], 'sub_checks': [{'description': 'A validation error message is shown on the form with text containing valid or URL', 'store_key': 'validation_error_message_shown', 'expected_value': 'true', 'extracted_value': '{{validation_error_message_shown}}', 'operator': 'equals', 'transforms': ['strip', 'lowercase']}, {'description': 'No kutt.to/ short link is generated or displayed on the page', 'store_key': 'no_kutt_to_short_link_generated', 'expected_value': 'true', 'extracted_value': '{{no_kutt_to_short_link_generated}}', 'operator': 'equals', 'transforms': []}], 'composite_operator': 'and', 'claim': 'Assert a validation error message is shown on the form (e.g. text containing "valid" or "URL") and that no "kutt.to/" short link is generated.'})
    
    async with testmu.step('PRIMARY: a URL validation error message is visible below the link input | HINTS: red error text under the shortened-link field Always answer true/false, nothing else.', instruction_id='a5071431-8481-40b8-96c4-6ebb211f5e69'):
        set_var('__cp_final', await testmu.vision_query(page, "PRIMARY: a URL validation error message is visible below the link input | HINTS: red error text under the shortened-link field Always answer true/false, nothing else.", ""))
    
    async with testmu.step('Assertion check', instruction_id='8f1fe4cc-38cd-4830-b3c0-455f7aa7c62b'):
        await testmu.verify_assertion(page, 'Assertion check', {'operator': ['equals'], 'assertion_operands': [], 'left_operand': None, 'right_operand': None, 'operands': [], 'sub_results': [{'description': 'Final verification — confirm the objective is fully achieved', 'passed': True, 'operator': 'equals', 'transforms': [], 'expected': 'true', 'extracted_value': '{{__cp_final}}', 'store_key': '__cp_final', 'variable_refs': {'{{__cp_final}}': 'true'}}], 'sub_checks': [{'description': 'Final verification — confirm the objective is fully achieved', 'store_key': '__cp_final', 'expected_value': 'true', 'extracted_value': '{{__cp_final}}', 'operator': 'equals', 'transforms': []}], 'composite_operator': 'and', 'claim': 'Type the invalid value "not-a-valid-url" into the input named "target" and submit the shortener form.\nWait for the response.\nAssert a validation error message is shown on the form (e.g. text containing "valid" or "URL") and that no "kutt.to/" short link is generated.\nDo not browse elsewhere.'})


if __name__ == "__main__":
    testmu.run(test)