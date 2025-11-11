from playwright.sync_api import sync_playwright, expect

def test_duckduckgo_search_first_result():
    with sync_playwright() as p:
        # Launch browser in headed mode
        browser = p.chromium.launch(headless=False, slow_mo=500)
        context = browser.new_context(viewport={"width": 1280, "height": 720})
        page = context.new_page()

        # Step 1: Open site
        page.goto("https://duckduckgo.com")

        # Step 2: Perform search
        page.fill("input[name='q']", "Thinkbridge")
        page.keyboard.press("Enter")

        # Step 3: Wait for results
        page.wait_for_selector("a[data-testid='result-title-a']", timeout=15000)

        # Step 4: Verify the first result is visible
        first_result = page.locator("a[data-testid='result-title-a']").first
        expect(first_result).to_be_visible()

        # Step 5: Print and assert title
        print("Page title:", page.title())
        assert "Thinkbridge" in page.title() or "thinkbridge" in page.title().lower()

        # Step 6: Take screenshot
        page.screenshot(path="test-results/duckduckgo_result.png")

        browser.close()
