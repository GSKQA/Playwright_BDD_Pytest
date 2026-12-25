from playwright.sync_api import sync_playwright
from dotenv import load_dotenv
import os
import pytest
import pytest_html
from datetime import datetime
load_dotenv()



@pytest.fixture(scope="function")
def page(request):

    headless_mode = False
    browser_name = str(os.getenv("APP_BROWSER")).lower()
    app_url = str(os.getenv("APP_URL"))

    with sync_playwright() as p:

        browser = None
        context = None

        try:
            launch_options = {"headless": headless_mode}

            match browser_name:
                case "chrome":
                    launch_options["channel"] = "chrome"
                    browser = p.chromium.launch(**launch_options)

                case "edge":
                    launch_options["channel"] = "msedge"
                    browser = p.chromium.launch(**launch_options)

                case "chromium":
                    browser = p.chromium.launch(**launch_options)

                case "firefox":
                    browser = p.firefox.launch(**launch_options)

                case "webkit":
                    browser = p.webkit.launch(**launch_options)

                case _:
                    raise ValueError(
                        f"Unsupported browser: {browser_name}"
                    )

            context = browser.new_context()
            page = context.new_page()

            # Store page against current pytest scenario
            request.node._playwright_page = page   # only for bdd framework

            page.goto(app_url)

            yield page

        finally:
            if context:
                context.close()

            if browser:
                browser.close()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):

    outcome = yield
    report = outcome.get_result()

    setattr(item, f"rep_{report.when}", report)

    if report.when == "call" and report.failed:

        print("\n========== SCREENSHOT CAPTURE STARTED ==========")

        # Retrieve stored Playwright page
        page = getattr(item, "_playwright_page", None)

        if page is None:
            print("ERROR: Page object not found!")
            return

        try:
            screenshot_dir = os.path.join(
                str(item.config.rootpath),
                "test-results",
                "screenshots"
            )

            os.makedirs(screenshot_dir, exist_ok=True)

            screenshot_path = os.path.join(
                screenshot_dir,
                f"{item.name}.png"
            )

            if not page.is_closed():

                # Capture screenshot
                page.screenshot(
                    path=screenshot_path,
                    full_page=True
                )

                print("Screenshot saved:", screenshot_path)

                # Attach screenshot to HTML report
                extras = getattr(report, "extras", [])

                extras.append(
                    pytest_html.extras.image(
                        screenshot_path,
                        name="Failure Screenshot"
                    )
                )

                report.extras = extras

                print("Screenshot attached to HTML report!")

        except Exception as e:
            print("Screenshot capture failed:", repr(e))

        print("========== SCREENSHOT CAPTURE COMPLETED ==========")

@pytest.fixture(scope="function")
def timestamp():
    execution_time = datetime.now().strftime("%Y%m%d%H%M%S_%f")
    print("Execution Timestamp:", execution_time)
    return execution_time
