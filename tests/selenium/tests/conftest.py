import os

import pytest
from dotenv import load_dotenv
from selenium import webdriver
from selenium.webdriver.edge.options import Options
from selenium.webdriver.support.ui import WebDriverWait


load_dotenv()


@pytest.fixture(scope="session")
def base_url() -> str:
    return os.getenv("BASE_URL", "http://localhost:3000").rstrip("/")


@pytest.fixture(scope="session")
def driver():
    """Start Edge through Selenium Manager; no local driver path is required."""
    options = Options()

    if os.getenv("HEADLESS", "0").lower() in {"1", "true", "yes"}:
        options.add_argument("--headless=new")

    options.add_argument("--start-maximized")

    user_data_dir = os.getenv("EDGE_USER_DATA_DIR", "").strip()
    if user_data_dir:
        options.add_argument(f"--user-data-dir={user_data_dir}")
        profile = os.getenv("EDGE_PROFILE_DIRECTORY", "Default").strip()
        if profile:
            options.add_argument(f"--profile-directory={profile}")

    browser = webdriver.Edge(options=options)
    browser.implicitly_wait(0)
    try:
        yield browser
    finally:
        browser.quit()


@pytest.fixture(scope="session")
def wait(driver):
    return WebDriverWait(driver, 15)

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    if report.when == "call" and report.failed:
        browser = item.funcargs.get("driver")

        if browser:
            screenshot_path = f"selenium-{item.name}-failure.png"
            browser.save_screenshot(screenshot_path)
            print(f"\nFailure screenshot saved: {screenshot_path}")
