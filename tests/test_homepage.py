from playwright.sync_api import sync_playwright
import os
def test_odoo_login_page():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

        page.goto(
            "http://localhost:8069/web/login?db=odoo_data"
        )

        page.wait_for_load_state("networkidle")

        print("Page title:", page.title())
        print("Page URL:", page.url)

        inputs = page.locator("input").evaluate_all(
            """elements => elements.map(el => ({
                name: el.name,
                type: el.type,
                placeholder: el.placeholder
            }))"""
        )

        print("Available input fields:", inputs)

        page.screenshot(path="screenshots/odoo_login_debug.png")

        browser.close()

def test_invalid_password():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

        page.goto("http://localhost:8069/web/login?db=odoo_data")
        page.wait_for_load_state("networkidle")

        page.locator("input[name='login']").fill("hello123@gmail.com")
        page.locator("input[name='password']").fill("WrongPassword123!")

        page.screenshot(path="screenshots/invalid_login_before.png")

        page.locator("button[type='submit']").click()
        page.wait_for_load_state("networkidle")

        page.screenshot(path="screenshots/invalid_login_after.png")

        assert "/web/login" in page.url
        assert page.locator(".alert-danger").is_visible()

        browser.close()
