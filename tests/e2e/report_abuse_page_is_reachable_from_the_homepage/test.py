import os
import testmu
from testmu import expect, var, set_var
from playwright.async_api import Page

testmu.configure(
    build="cb2317a9-e00c-48a2-8f8d-fec32516ff71",
    name="Web || sparshktestmuai || TC-173",
    tc_id="TC-173",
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
    async with testmu.step('Navigate to https://kutt.to', instruction_id='1c3ba5d3-6bd9-411d-a736-6ae6f9555991'):
        await page.goto("https://kutt.to")
    
    async with testmu.step('Clicking the Report link to open report abuse page', instruction_id='a24e40bf-4f83-4f11-a2cb-29c1093600ba'):
        _loc_1 = page.locator("internal:role=link[name=\"Report\"s]")
        
        await _loc_1.click()
    _condition_met = False
    _until_retries = 0
    while _until_retries < 10:
        print(f"[until-loop] iteration {_until_retries + 1}/10")
        async with testmu.step('PRIMARY: wait for the Report Abuse page to be loaded ("Report abuse." heading visible)', instruction_id='72dcec0f-54a2-4fdb-9077-aa962e2895c7'):
            await page.wait_for_timeout(1000)
        await page.wait_for_timeout(500)
        if await testmu.check_until_condition(page, 'the heading text "Report abuse." is visible'):
            _condition_met = True
            break
        _until_retries += 1
    set_var("__result__", {"condition_met": _condition_met, "retries": _until_retries + 1})
    _condition_met = False
    _until_retries = 0
    while _until_retries < 10:
        print(f"[until-loop] iteration {_until_retries + 1}/10")
        async with testmu.step('PRIMARY: wait for the report page to be loaded (heading text "Report abuse." visible)', instruction_id='4022d86d-fb08-4428-b837-df022de410c0'):
            await page.wait_for_timeout(500)
        await page.wait_for_timeout(500)
        if await testmu.check_until_condition(page, 'the heading text "Report abuse." is visible'):
            _condition_met = True
            break
        _until_retries += 1
    set_var("__result__", {"condition_met": _condition_met, "retries": _until_retries + 1})
    
    async with testmu.step('PRIMARY: the "Report abuse." page heading is visible | HINTS: centered near the top of the main content Always answer true/false, nothing else.', instruction_id='23a856d7-9221-437d-8516-30752914b34f'):
        set_var('__cp_final', await testmu.vision_query(page, "PRIMARY: the \"Report abuse.\" page heading is visible | HINTS: centered near the top of the main content Always answer true/false, nothing else.", ""))
    
    async with testmu.step('Assertion check', instruction_id='7f868979-b502-48a4-a57a-dc0a62a9ae62'):
        await testmu.verify_assertion(page, 'Assertion check', {'operator': ['equals'], 'assertion_operands': [], 'left_operand': None, 'right_operand': None, 'operands': [], 'sub_results': [{'description': 'Final verification — confirm the objective is fully achieved', 'passed': True, 'operator': 'equals', 'transforms': [], 'expected': 'true', 'extracted_value': '{{__cp_final}}', 'store_key': '__cp_final', 'variable_refs': {'{{__cp_final}}': 'true'}}], 'sub_checks': [{'description': 'Final verification — confirm the objective is fully achieved', 'store_key': '__cp_final', 'expected_value': 'true', 'extracted_value': '{{__cp_final}}', 'operator': 'equals', 'transforms': []}], 'composite_operator': 'and', 'claim': 'Click the "Report Abuse" link (href https://kutt.to/report).\nWait for the report page to load.\nDo not browse elsewhere.'})


if __name__ == "__main__":
    testmu.run(test)