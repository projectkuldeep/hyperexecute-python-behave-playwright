import json
import os
from urllib.parse import quote
from playwright.sync_api import sync_playwright

LT_USERNAME   = os.getenv("LT_USERNAME",   "<your user name>")
LT_ACCESS_KEY = os.getenv("LT_ACCESS_KEY", "<your access key>")

CAPABILITIES = {
    "browserName": "Chrome",
    "browserVersion": "latest",
    "LT:Options": {
        "platform": "Windows 10",
        "name": "Playwright HyperExecute Behave Test",
        "build": "Playwright HyperExecute Behave Build",
        "user": LT_USERNAME,
        "accessKey": LT_ACCESS_KEY,
        "video": True,
        "console": True,
        "network": True,
        "network.ws": True,
        "network.sse": True,
        "network.full.har": True,
        "visual": True,
    }
}


def before_scenario(context, scenario):
    context.playwright = sync_playwright().start()
    caps = quote(json.dumps(CAPABILITIES))
    cdp_url = f"wss://cdp.lambdatest.com/playwright?capabilities={caps}"
    context.browser = context.playwright.chromium.connect(cdp_url)
    context.page = context.browser.new_page()
    context.page.set_viewport_size({"width": 1900, "height": 1050})


def after_scenario(context, scenario):
    status = "passed" if scenario.status == "passed" else "failed"
    remark = "Form filled successfully" if status == "passed" else str(scenario.status)
    context.page.evaluate(
        "_ => {}",
        f'lambdatest_action: {{"action": "setTestStatus", "arguments": {{"status": "{status}", "remark": "{remark}"}}}}'
    )
    context.page.close()
    context.browser.close()
    context.playwright.stop()
