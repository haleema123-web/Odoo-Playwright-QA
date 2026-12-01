from playwright.sync_api import sync_playwright
import os
def test_valid_login():
  
    pass


def test_invalid_password():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

        page.goto("http://localhost:8069/web/login?db=odoo_data")
        page.wait_for_load_state("domcontentloaded")

        page.locator("input[name='login']").fill("hello123@gmail.com")
        page.locator("input[name='password']").fill("WrongPassword123!")

        page.screenshot(path="screenshots/invalid_login_before.png")

        page.locator("button[type='submit']").click()
        page.wait_for_load_state("domcontentloaded")

        page.screenshot(path="screenshots/invalid_login_after.png")

        assert "/web/login" in page.url

        browser.close()

def test_empty_login_fields():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

        page.goto("http://localhost:8069/web/login?db=odoo_data")
        page.wait_for_load_state("domcontentloaded")

        page.screenshot(path="screenshots/empty_login_before.png")

        page.locator("button[type='submit']").click()

        page.wait_for_load_state("domcontentloaded")
        page.screenshot(path="screenshots/empty_login_after.png")

        assert "/web/login" in page.url

        browser.close()

def test_invalid_email_format():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

        page.goto("http://localhost:8069/web/login?db=odoo_data")
        page.wait_for_load_state("domcontentloaded")

        page.locator("input[name='login']").fill("invalidemail")
        page.locator("input[name='password']").fill("SomePassword123!")

        page.screenshot(path="screenshots/invalid_email_before.png")

        page.locator("button[type='submit']").click()
        page.wait_for_load_state("domcontentloaded")

        page.screenshot(path="screenshots/invalid_email_after.png")

        assert "/web/login" in page.url

        browser.close()

