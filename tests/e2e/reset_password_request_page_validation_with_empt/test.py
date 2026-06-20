import os
import testmu
from testmu import expect, var, set_var
from playwright.async_api import Page

testmu.configure(
    build="51b011a2-b5c1-4d5d-ab8c-167fd9c113a7",
    name="Web || sparshktestmuai || TC-143",
    tc_id="TC-143",
    network=os.getenv("NETWORK", "false").lower() == "true",
    variables={"reset_request_form_renders": "false", "__cp_final": "false"},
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
    async with testmu.step('Navigate to https://kutt.to/reset-password', instruction_id='6817b802-129e-43db-a602-aca256e1db35'):
        await page.goto("https://kutt.to/reset-password")
    
    async with testmu.step('PRIMARY: Is a password reset request form visible on the page (with an email input for reset and a submit button)? Answer true or false.', instruction_id='6a0fe8fd-9c6a-470c-82e5-182f5bf8d40d'):
        set_var('reset_request_form_renders', await testmu.vision_query(page, "PRIMARY: Is a password reset request form visible on the page (with an email input for reset and a submit button)? Answer true or false.", ""))
    if await testmu.evaluate_branch(sub_checks=[{'description': 'reset request form is rendered/visible', 'store_key': 'reset_request_form_renders', 'expected_value': 'true', 'stored_value': '{{reset_request_form_renders}}', 'operator': 'equals', 'transforms': ['strip', 'lowercase']}], composite_operator="and"):
        page = await testmu.execute_kane_cli('@v16:leave the email field empty and click the submit button', page=page)
    
    async with testmu.step('PRIMARY: an on-page validation/error message indicating the email field is required is visible | HINTS: near the email input in the password reset form Always answer true/false, nothing else.', instruction_id='2bbd06a6-2d84-4482-9fb6-7c05dc52c700'):
        set_var('__cp_final', await testmu.vision_query(page, "PRIMARY: an on-page validation/error message indicating the email field is required is visible | HINTS: near the email input in the password reset form Always answer true/false, nothing else.", ""))


if __name__ == "__main__":
    testmu.run(test)