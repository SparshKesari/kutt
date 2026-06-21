import os
import testmu
from testmu import expect, var, set_var
from playwright.async_api import Page
from testmu import devtoolsNetworkQuery

testmu.configure(
    build="755a9b64-538e-47b7-b1c0-d11f12426c66",
    name="Web || sparshktestmuai || TC-260",
    tc_id="TC-260",
    network=os.getenv("NETWORK", "false").lower() == "true",
    variables={"main_document_status_code": "200", "page_contains_banned_text": "Link has been banned and removed because of malware or scam."},
    global_variables=[{"id": 0, "name": "email", "value": "tessa.holmgren.e6c1f496@example.com", "session_value": "tessa.holmgren.e6c1f496@example.com", "is_persist": False, "environment_id": 0, "environment_name": "No Env"}, {"id": 0, "name": "name", "value": "Tessa Holmgren", "session_value": "Tessa Holmgren", "is_persist": False, "environment_id": 0, "environment_name": "No Env"}, {"id": 0, "name": "url", "value": "https://example.com/test-link", "session_value": "https://example.com/test-link", "is_persist": False, "environment_id": 0, "environment_name": "No Env"}],
    devtools={"network": True},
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
    async with testmu.step('Navigate to https://kutt.to/banned', instruction_id='6181d39d-3bc1-4ce0-92d8-2b03aa951fdb'):
        await page.goto("https://kutt.to/banned")
    
    async with testmu.step('Extract the HTTP status code of the main document request for the currently loaded page https://kutt.to/banned.'):
        set_var('main_document_status_code', await devtoolsNetworkQuery('# Main document HTTP status code for https://kutt.to/banned\nreqs = network.requests(domain="kutt.to", path="/banned", resource_type="document")\nif not reqs:\n    # Fallback: any document request whose URL ends with /banned (handles redirects / query strings)\n    doc_reqs = network.requests(resource_type="document")\n    reqs = [r for r in doc_reqs if (r.url or "").startswith("https://kutt.to") and (r.path == "/banned")]\nif not reqs:\n    return ""\nreq = reqs[-1]\nstatus = req.response_status\nreturn "" if status is None else str(status)'))
    
    async with testmu.step('Assertion check', instruction_id='5d382226-28f2-47a0-946a-0e8ded51c413'):
        await testmu.verify_assertion(page, 'Assertion check', {'operator': ['equals'], 'assertion_operands': [], 'left_operand': None, 'right_operand': None, 'operands': [], 'sub_results': [{'description': 'status code of the main document (page load) request', 'passed': True, 'operator': 'equals', 'transforms': ['strip'], 'expected': '200', 'extracted_value': '{{main_document_status_code}}', 'store_key': 'main_document_status_code', 'variable_refs': {'{{main_document_status_code}}': '200'}}], 'sub_checks': [{'description': 'status code of the main document (page load) request', 'store_key': 'main_document_status_code', 'expected_value': '200', 'extracted_value': '{{main_document_status_code}}', 'operator': 'equals', 'transforms': ['strip']}], 'composite_operator': 'and', 'claim': 'Assert that the page is rendered successfully (HTTP 200)'})
    
    async with testmu.step('PRIMARY: the exact sentence/notice in the center of the page that contains the word "banned" (e.g., \'Link has been banned ...\'); role=text | HINTS: container=main centered content, near top-middle', instruction_id='429684b6-d938-4057-ba79-24c0354c4414'):
        set_var('page_contains_banned_text', await testmu.vision_query(page, "PRIMARY: the exact sentence/notice in the center of the page that contains the word \"banned\" (e.g., 'Link has been banned ...'); role=text | HINTS: container=main centered content, near top-middle", ""))
    
    async with testmu.step('Assertion check', instruction_id='9d35dab7-7ad0-4c1c-80e9-f9ff4de4e560'):
        await testmu.verify_assertion(page, 'Assertion check', {'operator': ['equals'], 'assertion_operands': [], 'left_operand': None, 'right_operand': None, 'operands': [], 'sub_results': [{'description': 'page contains the text banned', 'passed': True, 'operator': 'contains', 'transforms': ['strip', 'lowercase'], 'expected': 'banned', 'extracted_value': '{{page_contains_banned_text}}', 'store_key': 'page_contains_banned_text', 'variable_refs': {'{{page_contains_banned_text}}': 'Link has been banned and removed because of malware or scam.'}}], 'sub_checks': [{'description': 'page contains the text banned', 'store_key': 'page_contains_banned_text', 'expected_value': 'banned', 'extracted_value': '{{page_contains_banned_text}}', 'operator': 'contains', 'transforms': ['strip', 'lowercase']}], 'composite_operator': 'and', 'claim': "Assert that the page contains text indicating a banned state — the page must contain the text 'banned'"})


if __name__ == "__main__":
    testmu.run(test)