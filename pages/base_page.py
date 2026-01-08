"""
Base Page Object - Contains common methods for all page objects
"""
import os
from datetime import datetime
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.keys import Keys
from utils.wait_utils import WaitUtils
from utils.config import SCREENSHOTS_DIR, EXPLICIT_WAIT


class BasePage:
    """Base class for all page objects"""
    
    def __init__(self, driver):
        """
        Initialize base page
        
        Args:
            driver: WebDriver instance
        """
        self.driver = driver
        self.wait_utils = WaitUtils(driver)
        self.wait = WebDriverWait(driver, EXPLICIT_WAIT)
        self.actions = ActionChains(driver)
    
    # ============================================================================
    # Navigation Methods
    # ============================================================================
    
    def navigate_to(self, url):
        """Navigate to a URL"""
        self.driver.get(url)
    
    def get_current_url(self):
        """Get current page URL"""
        return self.driver.current_url
    
    def get_page_title(self):
        """Get page title"""
        return self.driver.title
    
    def refresh_page(self):
        """Refresh the current page"""
        self.driver.refresh()
    
    def go_back(self):
        """Navigate back"""
        self.driver.back()
    
    def go_forward(self):
        """Navigate forward"""
        self.driver.forward()
    
    # ============================================================================
    # Element Interaction Methods
    # ============================================================================
    
    def find_element(self, locator):
        """
        Find a single element
        
        Args:
            locator (tuple): Element locator (By.ID, "element_id")
            
        Returns:
            WebElement: Found element
        """
        return self.driver.find_element(*locator)
    
    def find_elements(self, locator):
        """
        Find multiple elements
        
        Args:
            locator (tuple): Element locator
            
        Returns:
            list: List of WebElements
        """
        return self.driver.find_elements(*locator)
    
    def click(self, locator):
        """
        Click on an element
        
        Args:
            locator (tuple): Element locator
        """
        element = self.wait_utils.wait_for_element_clickable(locator)
        element.click()
    
    def send_keys(self, locator, text):
        """
        Type text into an element
        
        Args:
            locator (tuple): Element locator
            text (str): Text to type
        """
        element = self.wait_utils.wait_for_element_visible(locator)
        element.clear()
        element.send_keys(text)
    
    def get_text(self, locator):
        """
        Get text from an element
        
        Args:
            locator (tuple): Element locator
            
        Returns:
            str: Element text
        """
        element = self.wait_utils.wait_for_element_visible(locator)
        return element.text
    
    def get_attribute(self, locator, attribute):
        """
        Get attribute value from an element
        
        Args:
            locator (tuple): Element locator
            attribute (str): Attribute name
            
        Returns:
            str: Attribute value
        """
        element = self.wait_utils.wait_for_element_present(locator)
        return element.get_attribute(attribute)
    
    def is_element_visible(self, locator, timeout=5):
        """
        Check if element is visible
        
        Args:
            locator (tuple): Element locator
            timeout (int): Wait timeout
            
        Returns:
            bool: True if visible, False otherwise
        """
        try:
            self.wait_utils.wait_for_element_visible(locator, timeout)
            return True
        except TimeoutException:
            return False
    
    def is_element_present(self, locator):
        """
        Check if element is present in DOM
        
        Args:
            locator (tuple): Element locator
            
        Returns:
            bool: True if present, False otherwise
        """
        try:
            self.driver.find_element(*locator)
            return True
        except NoSuchElementException:
            return False
    
    # ============================================================================
    # Advanced Interaction Methods
    # ============================================================================
    
    def hover_over_element(self, locator):
        """
        Hover over an element
        
        Args:
            locator (tuple): Element locator
        """
        element = self.wait_utils.wait_for_element_visible(locator)
        self.actions.move_to_element(element).perform()
    
    def double_click(self, locator):
        """
        Double click an element
        
        Args:
            locator (tuple): Element locator
        """
        element = self.wait_utils.wait_for_element_clickable(locator)
        self.actions.double_click(element).perform()
    
    def right_click(self, locator):
        """
        Right click an element
        
        Args:
            locator (tuple): Element locator
        """
        element = self.wait_utils.wait_for_element_clickable(locator)
        self.actions.context_click(element).perform()
    
    def scroll_to_element(self, locator):
        """
        Scroll to an element
        
        Args:
            locator (tuple): Element locator
        """
        element = self.wait_utils.wait_for_element_present(locator)
        self.driver.execute_script("arguments[0].scrollIntoView(true);", element)
    
    def scroll_to_bottom(self):
        """Scroll to bottom of page"""
        self.driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
    
    def scroll_to_top(self):
        """Scroll to top of page"""
        self.driver.execute_script("window.scrollTo(0, 0);")
    
    # ============================================================================
    # JavaScript Methods
    # ============================================================================
    
    def execute_script(self, script, *args):
        """
        Execute JavaScript
        
        Args:
            script (str): JavaScript code
            *args: Arguments to pass to script
            
        Returns:
            Any: Script return value
        """
        return self.driver.execute_script(script, *args)
    
    def click_with_js(self, locator):
        """
        Click element using JavaScript
        
        Args:
            locator (tuple): Element locator
        """
        element = self.find_element(locator)
        self.driver.execute_script("arguments[0].click();", element)
    
    # ============================================================================
    # Screenshot Methods
    # ============================================================================
    
    def take_screenshot(self, name=None):
        """
        Take a screenshot
        
        Args:
            name (str): Screenshot name (optional)
            
        Returns:
            str: Screenshot file path
        """
        if name is None:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            name = f"screenshot_{timestamp}"
        
        if not name.endswith('.png'):
            name += '.png'
        
        filepath = os.path.join(SCREENSHOTS_DIR, name)
        self.driver.save_screenshot(filepath)
        print(f"Screenshot saved: {filepath}")
        return filepath
    
    def take_element_screenshot(self, locator, name=None):
        """
        Take screenshot of a specific element
        
        Args:
            locator (tuple): Element locator
            name (str): Screenshot name (optional)
            
        Returns:
            str: Screenshot file path
        """
        element = self.wait_utils.wait_for_element_visible(locator)
        
        if name is None:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            name = f"element_screenshot_{timestamp}"
        
        if not name.endswith('.png'):
            name += '.png'
        
        filepath = os.path.join(SCREENSHOTS_DIR, name)
        element.screenshot(filepath)
        print(f"Element screenshot saved: {filepath}")
        return filepath
    
    # ============================================================================
    # Wait Methods
    # ============================================================================
    
    def wait_for_page_load(self, timeout=30):
        """
        Wait for page to load completely
        
        Args:
            timeout (int): Wait timeout
        """
        WebDriverWait(self.driver, timeout).until(
            lambda driver: driver.execute_script("return document.readyState") == "complete"
        )
    
    # ============================================================================
    # Window/Tab Methods
    # ============================================================================
    
    def switch_to_window(self, window_index):
        """
        Switch to a specific window/tab
        
        Args:
            window_index (int): Window index
        """
        windows = self.driver.window_handles
        self.driver.switch_to.window(windows[window_index])
    
    def get_window_count(self):
        """
        Get number of open windows/tabs
        
        Returns:
            int: Number of windows
        """
        return len(self.driver.window_handles)
    
    def close_current_window(self):
        """Close current window/tab"""
        self.driver.close()
