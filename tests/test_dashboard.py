import os
from playwright.sync_api import sync_playwright

def test_dashboard_load():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        page.goto("http://localhost:8069/web/login?db=odoo_data")
        page.wait_for_load_state("domcontentloaded")

        page.locator("input[name='login']").fill("hello123@gmail.com")
        page.locator("input[name='password']").fill(os.environ["ODOO_PASSWORD"])
        page.locator("button[type='submit']").click()

        page.wait_for_url(
            lambda url: "/web/login" not in str(url),
            timeout=60000
        )

        page.wait_for_load_state("domcontentloaded")

        page.screenshot(path="screenshots/dashboard.png")

        assert page.url.rstrip("/").endswith("/odoo")

        browser.close()



