"""
Pytest configuration and fixtures
"""
import pytest
from utils.driver_factory import DriverFactory
from utils.config import SCREENSHOTS_DIR, SCREENSHOT_ON_FAILURE
import os
from datetime import datetime


@pytest.fixture(scope="function")
def driver(request):
    """
    Create and provide a WebDriver instance for each test
    
    Yields:
        WebDriver: Configured browser instance
    """
    # Create driver
    driver = DriverFactory.get_driver()
    
    yield driver
    
    # Teardown: Take screenshot on failure
    if SCREENSHOT_ON_FAILURE and request.node.rep_call.failed:
        test_name = request.node.name
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        screenshot_name = f"FAILED_{test_name}_{timestamp}.png"
        screenshot_path = os.path.join(SCREENSHOTS_DIR, screenshot_name)
        
        driver.save_screenshot(screenshot_path)
        print(f"\n[SCREENSHOT] Failure screenshot saved: {screenshot_path}")
    
    # Close browser
    driver.quit()


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """
    Hook to make test result available to fixtures
    Used for taking screenshots on test failure
    """
    outcome = yield
    rep = outcome.get_result()
    setattr(item, f"rep_{rep.when}", rep)


def pytest_configure(config):
    """Configure pytest with custom markers"""
    config.addinivalue_line(
        "markers", "smoke: Mark test as a smoke test"
    )
    config.addinivalue_line(
        "markers", "regression: Mark test as a regression test"
    )
    config.addinivalue_line(
        "markers", "slow: Mark test as slow running"
    )
