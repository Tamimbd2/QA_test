"""
WebDriver Factory - Creates and configures browser instances
"""
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.firefox.service import Service as FirefoxService
from selenium.webdriver.edge.service import Service as EdgeService
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions
from selenium.webdriver.edge.options import Options as EdgeOptions
from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.firefox import GeckoDriverManager
from webdriver_manager.microsoft import EdgeChromiumDriverManager
from utils.config import (
    BROWSER, HEADLESS, IMPLICIT_WAIT, PAGE_LOAD_TIMEOUT,
    CHROME_OPTIONS, FIREFOX_OPTIONS
)


class DriverFactory:
    """Factory class to create WebDriver instances"""
    
    @staticmethod
    def get_driver(browser=None, headless=None):
        """
        Create and return a WebDriver instance
        
        Args:
            browser (str): Browser name (chrome, firefox, edge)
            headless (bool): Run browser in headless mode
            
        Returns:
            WebDriver: Configured WebDriver instance
        """
        browser = browser or BROWSER
        headless = headless if headless is not None else HEADLESS
        
        if browser.lower() == "chrome":
            return DriverFactory._create_chrome_driver(headless)
        elif browser.lower() == "firefox":
            return DriverFactory._create_firefox_driver(headless)
        elif browser.lower() == "edge":
            return DriverFactory._create_edge_driver(headless)
        else:
            raise ValueError(f"Unsupported browser: {browser}")
    
    @staticmethod
    def _create_chrome_driver(headless=False):
        """Create Chrome WebDriver"""
        options = ChromeOptions()
        
        # Add options from config
        for option in CHROME_OPTIONS:
            options.add_argument(option)
        
        if headless:
            options.add_argument("--headless")
            options.add_argument("--window-size=1920,1080")
        
        # Disable automation flags
        options.add_experimental_option("excludeSwitches", ["enable-automation"])
        options.add_experimental_option('useAutomationExtension', False)
        
        driver = webdriver.Chrome(
            service=ChromeService(ChromeDriverManager().install()),
            options=options
        )
        
        DriverFactory._configure_driver(driver)
        return driver
    
    @staticmethod
    def _create_firefox_driver(headless=False):
        """Create Firefox WebDriver"""
        options = FirefoxOptions()
        
        for option in FIREFOX_OPTIONS:
            options.add_argument(option)
        
        if headless:
            options.add_argument("--headless")
            options.add_argument("--window-size=1920,1080")
        
        driver = webdriver.Firefox(
            service=FirefoxService(GeckoDriverManager().install()),
            options=options
        )
        
        DriverFactory._configure_driver(driver)
        return driver
    
    @staticmethod
    def _create_edge_driver(headless=False):
        """Create Edge WebDriver"""
        options = EdgeOptions()
        
        if headless:
            options.add_argument("--headless")
            options.add_argument("--window-size=1920,1080")
        
        options.add_argument("--start-maximized")
        
        driver = webdriver.Edge(
            service=EdgeService(EdgeChromiumDriverManager().install()),
            options=options
        )
        
        DriverFactory._configure_driver(driver)
        return driver
    
    @staticmethod
    def _configure_driver(driver):
        """Configure common driver settings"""
        driver.implicitly_wait(IMPLICIT_WAIT)
        driver.set_page_load_timeout(PAGE_LOAD_TIMEOUT)
        
        if not HEADLESS:
            driver.maximize_window()
