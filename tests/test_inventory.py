import os
from playwright.sync_api import sync_playwright


def login_to_odoo(page):
    page.goto("http://localhost:8069/web/login?db=odoo_data")
    page.wait_for_load_state("domcontentloaded")

    page.locator("input[name='login']").fill("hello123@gmail.com")
    page.locator("input[name='password']").fill(os.environ["ODOO_PASSWORD"])
    page.locator("button[type='submit']").click()
    
    page.wait_for_url(
        lambda url: "/web/login" not in str(url),
        timeout=60000
    )


def test_inventory_module():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

        login_to_odoo(page)

        page.goto("http://localhost:8069/odoo")
        page.wait_for_load_state("domcontentloaded")
        page.wait_for_timeout(4000)

        page.screenshot(path="screenshots/inventory_dashboard.png")

        print("Dashboard:", page.locator("body").inner_text()[:1500])

        browser.close()
