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

    page.wait_for_load_state("domcontentloaded")
    page.wait_for_timeout(3000)


def test_sales_module():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

        login_to_odoo(page)

        page.goto("http://localhost:8069/odoo/sales")
        page.wait_for_load_state("domcontentloaded")
        page.wait_for_timeout(4000)

        page.screenshot(path="screenshots/sales_module.png")

        print("Sales URL:", page.url)
        print(page.locator("body").inner_text()[:1500])

        assert page.locator("body").is_visible()

        browser.close()


def test_quotations_page():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

        login_to_odoo(page)

        page.goto("http://localhost:8069/odoo/sales")
        page.wait_for_load_state("domcontentloaded")
        page.wait_for_timeout(4000)

        page.screenshot(path="screenshots/quotations_page.png")

        assert page.locator("body").is_visible()

        browser.close()


def test_create_quotation_form():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

        login_to_odoo(page)

        page.goto("http://localhost:8069/odoo/sales")
        page.wait_for_load_state("domcontentloaded")
        page.wait_for_timeout(4000)

        page.get_by_role("button", name="New").click()
        page.wait_for_timeout(3000)

        page.screenshot(path="screenshots/new_quotation_form.png")

        assert page.locator("body").is_visible()

        browser.close()


def test_select_customer():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

        login_to_odoo(page)

        page.goto("http://localhost:8069/odoo/sales")
        page.wait_for_load_state("domcontentloaded")
        page.wait_for_timeout(4000)

        page.get_by_role("button", name="New").click()
        page.wait_for_timeout(3000)

        customer = page.locator(".o_field_many2one input").first
        customer.fill("Azure")
        page.wait_for_timeout(3000)

        page.screenshot(path="screenshots/customer_dropdown_debug.png")

        print("Customer suggestions:")
        print(page.locator("body").inner_text()[-2000:])

        browser.close()


def test_save_quotation():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

        login_to_odoo(page)

        page.goto("http://localhost:8069/odoo/sales")
        page.wait_for_load_state("domcontentloaded")
        page.wait_for_timeout(4000)

        page.get_by_role("button", name="New").click()
        page.wait_for_timeout(3000)

        customer = page.locator(".o_field_many2one input").first
        customer.fill("Azure")
        page.wait_for_timeout(3000)

        suggestions = page.locator(
            ".o-autocomplete--dropdown-item"
        )

        if suggestions.count() == 0:
            page.screenshot(path="screenshots/customer_not_found.png")
            print("Customer dropdown not found.")
            print(page.locator("body").inner_text()[-2000:])
            browser.close()
            assert False, "No customer suggestions appeared."

        suggestions.first.click()
        page.wait_for_timeout(1500)

        page.screenshot(path="screenshots/quotation_before_save.png")

        page.get_by_role("button", name="Save").click()
        page.wait_for_timeout(3000)

        page.screenshot(path="screenshots/quotation_after_save.png")

        print("Quotation URL:", page.url)

        assert page.locator("body").is_visible()

        browser.close()

def test_search_sales_order():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

        login_to_odoo(page)

        page.goto("http://localhost:8069/odoo/sales")
        page.wait_for_load_state("domcontentloaded")
        page.wait_for_timeout(4000)

        search_box = page.locator("input.o_searchview_input")
        search_box.fill("S00023")
        search_box.press("Enter")

        page.wait_for_timeout(3000)

        page.screenshot(path="screenshots/search_sales_order.png")

        print("Search results:")
        print(page.locator("body").inner_text()[-1500:])

        assert page.get_by_text("S00023", exact=False).first.is_visible()

        browser.close()

