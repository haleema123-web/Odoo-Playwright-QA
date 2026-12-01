
from playwright.sync_api import sync_playwright
import os
def test_sales_module():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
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

        page.wait_for_timeout(5000)

        page.goto("http://localhost:8069/odoo/sales")
        page.wait_for_load_state("domcontentloaded")
        page.wait_for_timeout(3000)

        page.screenshot(path="screenshots/sales_module.png")

        print("Sales URL:", page.url)
        print("Sales page:", page.locator("body").inner_text()[:1500])

        assert page.locator("body").is_visible()

        browser.close()

def test_create_quotation_form():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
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

        page.wait_for_timeout(3000)
        page.goto("http://localhost:8069/odoo/sales")
        page.wait_for_load_state("domcontentloaded")
        page.wait_for_timeout(4000)

        page.get_by_role("button", name="New").click()
        page.wait_for_timeout(3000)

        page.screenshot(path="screenshots/new_quotation_form.png")

        print("New quotation URL:", page.url)
        print("Form content:", page.locator("body").inner_text()[:1500])

        assert page.locator("body").is_visible()

        browser.close()

def test_select_customer():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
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

        page.wait_for_timeout(3000)
        page.goto("http://localhost:8069/odoo/sales")
        page.wait_for_load_state("domcontentloaded")
        page.wait_for_timeout(4000)

        page.get_by_role("button", name="New").click()
        page.wait_for_timeout(3000)

        customer = page.locator(
            ".o_field_many2one input"
        ).first

        customer.fill("Azure Interior")
        page.wait_for_timeout(2000)

        page.screenshot(path="screenshots/select_customer.png")

        print("Customer suggestions:", page.locator("body").inner_text()[-1000:])

        assert customer.is_visible()

        browser.close()


