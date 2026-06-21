import os
import testmu
from testmu import expect, var, set_var
from playwright.async_api import Page

testmu.configure(
    build="c1e33d23-175f-4f35-a1df-902c505b824c",
    name="Verify Banned Page Content",
    tc_id="TC-224",
    network=os.getenv("NETWORK", "false").lower() == "true",
    variables={"banned_word_present": "Link has been banned and removed because of malware or scam.", "__cp_final": "true"},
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
    async with testmu.step('Navigate to https://kutt.to', instruction_id='5ab0f745-2d91-4ba5-a116-1ce7fff3a336'):
        await page.goto("https://kutt.to")
    
    async with testmu.step('Navigate to https://kutt.to/banned', instruction_id='40c143d8-8ec7-41f6-a321-f11f03116fe9'):
        await page.goto("https://kutt.to/banned")
    
    async with testmu.step('PRIMARY: the exact text of the main message in the center of the page that contains the word "banned" (e.g., \'Link has been ...\'); role=text | HINTS: center of page, large heading-style sentence', instruction_id='939ff93d-7adc-4211-99f2-992c783744c0'):
        set_var('banned_word_present', await testmu.vision_query(page, "PRIMARY: the exact text of the main message in the center of the page that contains the word \"banned\" (e.g., 'Link has been ...'); role=text | HINTS: center of page, large heading-style sentence", ""))
    
    async with testmu.step('Assertion check', instruction_id='bc01dbca-c572-417e-ba41-1556d3b9578e'):
        await testmu.verify_assertion(page, 'Assertion check', {'operator': ['equals'], 'assertion_operands': [], 'left_operand': None, 'right_operand': None, 'operands': [], 'sub_results': [{'description': 'Page heading or body text contains the word banned (case-insensitive)', 'passed': True, 'operator': 'contains', 'transforms': ['strip', 'lowercase'], 'expected': 'banned', 'extracted_value': '{{banned_word_present}}', 'store_key': 'banned_word_present', 'variable_refs': {'{{banned_word_present}}': 'Link has been banned and removed because of malware or scam.'}}], 'sub_checks': [{'description': 'Page heading or body text contains the word banned (case-insensitive)', 'store_key': 'banned_word_present', 'expected_value': 'banned', 'extracted_value': '{{banned_word_present}}', 'operator': 'contains', 'transforms': ['strip', 'lowercase']}], 'composite_operator': 'and', 'claim': 'Assert that the /banned page contains the word banned (case-insensitive) in a heading or body text'})
    
    async with testmu.step('PRIMARY: the main page message includes the word "banned" | HINTS: centered heading/body text near top-middle of the page Always answer true/false, nothing else.', instruction_id='5021da61-c753-469e-9163-fffab007d5d1'):
        set_var('__cp_final', await testmu.vision_query(page, "PRIMARY: the main page message includes the word \"banned\" | HINTS: centered heading/body text near top-middle of the page Always answer true/false, nothing else.", ""))
    
    async with testmu.step('Assertion check', instruction_id='6229f473-1d5b-43d7-9cfc-7bfd98344592'):
        await testmu.verify_assertion(page, 'Assertion check', {'operator': ['equals'], 'assertion_operands': [], 'left_operand': None, 'right_operand': None, 'operands': [], 'sub_results': [{'description': 'Final verification — confirm the objective is fully achieved', 'passed': True, 'operator': 'equals', 'transforms': ['strip', 'lowercase'], 'expected': 'true', 'extracted_value': '{{__cp_final}}', 'store_key': '__cp_final', 'variable_refs': {'{{__cp_final}}': 'true'}}], 'sub_checks': [{'description': 'Final verification — confirm the objective is fully achieved', 'store_key': '__cp_final', 'expected_value': 'true', 'extracted_value': '{{__cp_final}}', 'operator': 'equals', 'transforms': ['strip', 'lowercase']}], 'composite_operator': 'and', 'claim': "Navigate directly to /banned and assert that the page contains the word 'banned' (case-insensitive) in a heading or body text. Do not browse elsewhere."})


if __name__ == "__main__":
    testmu.run(test)