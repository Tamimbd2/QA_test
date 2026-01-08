"""
Configuration settings for the test framework
"""
import os
from pathlib import Path

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent
SCREENSHOTS_DIR = os.path.join(BASE_DIR, "screenshots")
REPORTS_DIR = os.path.join(BASE_DIR, "reports")

# Create directories if they don't exist
os.makedirs(SCREENSHOTS_DIR, exist_ok=True)
os.makedirs(REPORTS_DIR, exist_ok=True)

# Browser configuration
BROWSER = "chrome"  # Options: chrome, firefox, edge
HEADLESS = False  # Set to True for headless mode
IMPLICIT_WAIT = 10  # seconds
EXPLICIT_WAIT = 20  # seconds
PAGE_LOAD_TIMEOUT = 30  # seconds

# Application URLs
BASE_URL = "https://www.daraz.pk"
HOMEPAGE_URL = BASE_URL

# Test data
TEST_SEARCH_QUERY = "laptop"
TEST_CATEGORY = "Electronics"

# Browser options
CHROME_OPTIONS = [
    "--start-maximized",
    "--disable-notifications",
    "--disable-popup-blocking",
    "--disable-blink-features=AutomationControlled"
]

FIREFOX_OPTIONS = [
    "--start-maximized"
]

# Screenshot settings
SCREENSHOT_ON_FAILURE = True
SCREENSHOT_FORMAT = "png"
