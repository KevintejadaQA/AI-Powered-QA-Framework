
from playwright.sync_api import sync_playwright


def test_chromium_opens_browser():
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=True)

        try:
            page = browser.new_page()
            response = page.goto(
                "https://example.com",
                wait_until="domcontentloaded"
            )

            assert response is not None
            assert response.status == 200
            assert page.title() == "Example Domain"
            assert "This domain is for use" in page.locator("body").inner_text()

        finally:
            browser.close()
