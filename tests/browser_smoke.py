"""Optional local UI smoke test: start server and install Playwright first."""
from playwright.sync_api import sync_playwright
import os
base=os.environ.get("I360_TEST_URL","http://127.0.0.1:8765")
with sync_playwright() as p:
    config={"headless":True,"args":["--no-sandbox"]}
    if os.environ.get("CHROMIUM_PATH"):config["executable_path"]=os.environ["CHROMIUM_PATH"]
    browser=p.chromium.launch(**config)
    page=browser.new_page(viewport={"width":1440,"height":1000})
    errors=[]
    page.on("pageerror",lambda e:errors.append(str(e)))
    page.goto(base)
    page.wait_for_selector("#item-L1")
    assert page.locator(".criterion").count()==24
    page.screenshot(path="docs/dashboard.png")
    page.get_by_role("button",name="Load synthetic case").click()
    assert "23 / 24 rated" in page.locator("#progress").inner_text()
    page.get_by_role("button",name="Calculate assessment").click()
    page.wait_for_selector(".metric")
    assert "41.3" in page.locator("#report").inner_text()
    assert "95.8%" in page.locator("#report").inner_text()
    assert "SYNTHETIC" in page.locator("#report").inner_text()
    page.evaluate("document.getElementById('results').scrollIntoView()")
    page.wait_for_timeout(450)
    page.screenshot(path="docs/example-report.png")
    page.locator("#matchText").fill("customer interview transcripts unmet needs")
    page.get_by_role("button",name="Find relevant criteria").click()
    page.wait_for_selector("#matches a")
    assert "C1" in page.locator("#matches").inner_text()
    with page.expect_download() as d:page.get_by_role("button",name="Report JSON").click()
    assert d.value.suggested_filename=="innovate360-report.json"
    page.locator("#score-L1").select_option("3")
    assert page.locator("#export").is_disabled()
    page.get_by_role("button",name="Calculate assessment").click()
    page.wait_for_selector(".metric")
    assert "42.4" in page.locator("#report").inner_text()
    page.set_viewport_size({"width":390,"height":844})
    page.evaluate("window.scrollTo(0,0)")
    page.wait_for_timeout(300)
    assert page.evaluate("document.documentElement.scrollWidth <= window.innerWidth")
    page.screenshot(path="docs/mobile.png")
    assert not errors,errors
    browser.close()
print("Browser smoke: desktop, mobile overflow, demonstration, scoring, retrieval, exports, stale results passed.")
