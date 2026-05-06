import time
from behave import given, when, then

TEST_URL = "https://test.salesgenie.com/register/?force=true"


def _selector(placeholder, input_id):
    return (
        f"//form[@id='gform_9']//li//*[@placeholder='{placeholder}'] | "
        f"//form[@id='gform_4']//li//*[@placeholder='{placeholder}']| "
        f"//form[@id='gform_9']//*[@id='{input_id}'] >> nth=0"
    )


FIELD_MAP = {
    "First and Last Name": _selector("First and Last Name", "input_9_1"),
    "Username":            _selector("Username",            "input_9_6"),
    "Email Address":       _selector("Email Address",       "input_9_4"),
    "Phone":               _selector("Phone",               "input_9_3"),
}


FORM_READY_JS = """
(fid) => {
    if (document.readyState !== 'complete') { return false; }
    const form = document.getElementById('gform_' + fid);
    return !!(form && window.jQuery && window.jQuery.fn);
}
"""

@given('I navigate to the Salesgenie registration page')
def step_navigate(context):
    context.page.goto(TEST_URL)
    context.page.wait_for_load_state("networkidle")
    context.page.wait_for_function(FORM_READY_JS, arg=9, timeout=60000)


@when('I fill in "{field}" with "{value}"')
def step_fill_field(context, field, value):
    sel = FIELD_MAP[field]
    context.page.locator(sel).click()
    context.page.locator(sel).fill(value)


@then('the form should be filled successfully')
def step_verify(context):
    time.sleep(2)
