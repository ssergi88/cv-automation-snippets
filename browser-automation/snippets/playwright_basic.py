"""Demo mínima de Playwright: lanzar, navegar, screenshot, cerrar."""
from playwright.sync_api import sync_playwright


def main():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        try:
            page = browser.new_page()
            page.goto("https://example.com", wait_until="domcontentloaded")
            page.screenshot(path="screenshot_example.png", full_page=True)
        finally:
            browser.close()


if __name__ == "__main__":
    main()
