import time
from playwright.sync_api import sync_playwright

TEST_URL = "https://test.salesgenie.com/register/?force=true"


def _selector(placeholder, input_id):
    return (
        f"//form[@id='gform_9']//li//*[@placeholder='{placeholder}'] | "
        f"//form[@id='gform_4']//li//*[@placeholder='{placeholder}']| "
        f"//form[@id='gform_9']//*[@id='{input_id}'] >> nth=0"
    )


def fill_registration_form():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        page.set_viewport_size({"width": 1900, "height": 1050})
        page.goto(TEST_URL)
        page.wait_for_load_state("networkidle")
        page.wait_for_function(
            "(fid) => { if (document.readyState !== 'complete') { return false; } "
            "const form = document.getElementById('gform_' + fid); "
            "return !!(form && window.jQuery && window.jQuery.fn); }",
            arg=9,
            timeout=60000,
        )

        fields = [
            (_selector("First and Last Name", "input_9_1"), "Kuldeep Singh"),
            (_selector("Username",            "input_9_6"), "testmu"),
            (_selector("Email Address",       "input_9_4"), "kuldeeps@testmuai.com"),
            (_selector("Phone",               "input_9_3"), "(111) 111-1111"),
        ]

        for sel, value in fields:
            page.locator(sel).click()
            page.locator(sel).fill(value)

        time.sleep(3)
        browser.close()


if __name__ == "__main__":
    fill_registration_form()
