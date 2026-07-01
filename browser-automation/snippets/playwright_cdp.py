"""Demo mínima de conexión a Chrome via CDP (Chrome DevTools Protocol)."""
from playwright.sync_api import sync_playwright


CDP_URL = "http://127.0.0.1:9222"


def main():
    with sync_playwright() as p:
        browser = p.chromium.connect_over_cdp(CDP_URL)
        try:
            pages = browser.contexts[0].pages if browser.contexts else []
            for i, page in enumerate(pages):
                print(f"Pestaña {i}: {page.url} — {page.title()}")

            if pages:
                pages[0].screenshot(path="screenshot_cdp.png")
        finally:
            browser.close()


if __name__ == "__main__":
    main()
