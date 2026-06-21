import os
import testmu
from testmu import expect, var, set_var
from playwright.async_api import Page

testmu.configure(
    build="b3fb4d2f-b476-4647-b49c-995aa3bffbf5",
    name="Web || sparshktestmuai || TC-210",
    tc_id="TC-210",
    network=os.getenv("NETWORK", "false").lower() == "true",
    variables={"shortened_url_contains_kutt_to_in_result_area": "kutt.to/ZVgMfF", "__cp_final": "true"},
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
    async with testmu.step('Navigate to https://kutt.to', instruction_id='fd559049-d464-467b-8ced-a598a5020ba7'):
        await page.goto("https://kutt.to")
    
    async with testmu.step('Typing https://example.com into the target URL field', instruction_id='7ccbe98b-93e1-4b0d-b0e4-2e382a4edc2b'):
        element_0 = page.locator("internal:role=textbox[name=\"target\"i]")
        
        await element_0.click()
        await element_0.fill("https://example.com")
    
    async with testmu.step('Press Enter', instruction_id='1aa94f55-1320-4751-9e57-b3247063d0ef'):
        await page.wait_for_timeout(500)
        await page.keyboard.press('Enter')
    
    async with testmu.step('Waiting for the shortened URL result to finish rendering', instruction_id='35350313-2772-4acf-aa40-efb2bfd3ced3'):
        await page.wait_for_timeout(800)
    
    async with testmu.step('Waiting briefly for the shortened link to fully render', instruction_id='634d88e9-c26f-4b6b-bf22-6489a9b9c8e7'):
        await page.wait_for_timeout(300)
    
    async with testmu.step('PRIMARY: the generated shortened URL shown near the top-center result area (the short link text starting with "kutt.to/")', instruction_id='5cb984a3-f74c-48ba-a969-74e15f0746c0'):
        set_var('shortened_url_contains_kutt_to_in_result_area', await testmu.vision_query(page, "PRIMARY: the generated shortened URL shown near the top-center result area (the short link text starting with \"kutt.to/\")", ""))
    
    async with testmu.step('Assertion check', instruction_id='a380035a-7573-407d-8451-df67c07e9279'):
        await testmu.verify_assertion(page, 'Assertion check', {'operator': ['equals'], 'assertion_operands': [], 'left_operand': None, 'right_operand': None, 'operands': [], 'sub_results': [{'description': 'A shortened URL containing "kutt.to/" appears in the result area', 'passed': True, 'operator': 'contains', 'transforms': ['strip'], 'expected': 'kutt.to/', 'extracted_value': '{{shortened_url_contains_kutt_to_in_result_area}}', 'store_key': 'shortened_url_contains_kutt_to_in_result_area', 'variable_refs': {'{{shortened_url_contains_kutt_to_in_result_area}}': 'kutt.to/ZVgMfF'}}], 'sub_checks': [{'description': 'A shortened URL containing "kutt.to/" appears in the result area', 'store_key': 'shortened_url_contains_kutt_to_in_result_area', 'expected_value': 'kutt.to/', 'extracted_value': '{{shortened_url_contains_kutt_to_in_result_area}}', 'operator': 'contains', 'transforms': ['strip']}], 'composite_operator': 'and', 'claim': 'Assert a shortened URL containing "kutt.to/" appears in the result area.'})
    
    async with testmu.step('PRIMARY: a shortened link beginning with "kutt.to/" is visible in the results area | HINTS: top center above the URL input Always answer true/false, nothing else.', instruction_id='73a8d7bf-475f-4230-9ce3-88c99b8d76e7'):
        set_var('__cp_final', await testmu.vision_query(page, "PRIMARY: a shortened link beginning with \"kutt.to/\" is visible in the results area | HINTS: top center above the URL input Always answer true/false, nothing else.", ""))
    
    async with testmu.step('Assertion check', instruction_id='e441dcf9-d85f-43c4-8603-4752ce56c853'):
        await testmu.verify_assertion(page, 'Assertion check', {'operator': ['equals'], 'assertion_operands': [], 'left_operand': None, 'right_operand': None, 'operands': [], 'sub_results': [{'description': 'Final verification — confirm the objective is fully achieved', 'passed': True, 'operator': 'equals', 'transforms': [], 'expected': 'true', 'extracted_value': '{{__cp_final}}', 'store_key': '__cp_final', 'variable_refs': {'{{__cp_final}}': 'true'}}], 'sub_checks': [{'description': 'Final verification — confirm the objective is fully achieved', 'store_key': '__cp_final', 'expected_value': 'true', 'extracted_value': '{{__cp_final}}', 'operator': 'equals', 'transforms': []}], 'composite_operator': 'and', 'claim': 'In the form, type "https://example.com" into the input named "target" and submit the shortener form.\nWait for the result to render.\nAssert a shortened URL containing "kutt.to/" appears in the result area.\nDo not browse elsewhere.'})


if __name__ == "__main__":
    testmu.run(test)