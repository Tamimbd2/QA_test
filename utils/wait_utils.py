"""
Wait utilities for common wait conditions
"""
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException
from utils.config import EXPLICIT_WAIT


class WaitUtils:
    """Utility class for wait operations"""
    
    def __init__(self, driver, timeout=EXPLICIT_WAIT):
        """
        Initialize wait utilities
        
        Args:
            driver: WebDriver instance
            timeout (int): Default timeout in seconds
        """
        self.driver = driver
        self.timeout = timeout
        self.wait = WebDriverWait(driver, timeout)
    
    def wait_for_element_visible(self, locator, timeout=None):
        """
        Wait for element to be visible
        
        Args:
            locator (tuple): Element locator (By.ID, "element_id")
            timeout (int): Custom timeout
            
        Returns:
            WebElement: The visible element
        """
        timeout = timeout or self.timeout
        try:
            wait = WebDriverWait(self.driver, timeout)
            return wait.until(EC.visibility_of_element_located(locator))
        except TimeoutException:
            raise TimeoutException(f"Element {locator} not visible after {timeout} seconds")
    
    def wait_for_element_clickable(self, locator, timeout=None):
        """
        Wait for element to be clickable
        
        Args:
            locator (tuple): Element locator
            timeout (int): Custom timeout
            
        Returns:
            WebElement: The clickable element
        """
        timeout = timeout or self.timeout
        try:
            wait = WebDriverWait(self.driver, timeout)
            return wait.until(EC.element_to_be_clickable(locator))
        except TimeoutException:
            raise TimeoutException(f"Element {locator} not clickable after {timeout} seconds")
    
    def wait_for_element_present(self, locator, timeout=None):
        """
        Wait for element to be present in DOM
        
        Args:
            locator (tuple): Element locator
            timeout (int): Custom timeout
            
        Returns:
            WebElement: The present element
        """
        timeout = timeout or self.timeout
        try:
            wait = WebDriverWait(self.driver, timeout)
            return wait.until(EC.presence_of_element_located(locator))
        except TimeoutException:
            raise TimeoutException(f"Element {locator} not present after {timeout} seconds")
    
    def wait_for_elements_present(self, locator, timeout=None):
        """
        Wait for multiple elements to be present
        
        Args:
            locator (tuple): Element locator
            timeout (int): Custom timeout
            
        Returns:
            list: List of WebElements
        """
        timeout = timeout or self.timeout
        try:
            wait = WebDriverWait(self.driver, timeout)
            return wait.until(EC.presence_of_all_elements_located(locator))
        except TimeoutException:
            raise TimeoutException(f"Elements {locator} not present after {timeout} seconds")
    
    def wait_for_text_in_element(self, locator, text, timeout=None):
        """
        Wait for specific text to appear in element
        
        Args:
            locator (tuple): Element locator
            text (str): Text to wait for
            timeout (int): Custom timeout
            
        Returns:
            bool: True if text appears
        """
        timeout = timeout or self.timeout
        try:
            wait = WebDriverWait(self.driver, timeout)
            return wait.until(EC.text_to_be_present_in_element(locator, text))
        except TimeoutException:
            raise TimeoutException(f"Text '{text}' not found in {locator} after {timeout} seconds")
    
    def wait_for_url_contains(self, partial_url, timeout=None):
        """
        Wait for URL to contain specific text
        
        Args:
            partial_url (str): Partial URL to wait for
            timeout (int): Custom timeout
            
        Returns:
            bool: True if URL contains text
        """
        timeout = timeout or self.timeout
        try:
            wait = WebDriverWait(self.driver, timeout)
            return wait.until(EC.url_contains(partial_url))
        except TimeoutException:
            raise TimeoutException(f"URL does not contain '{partial_url}' after {timeout} seconds")
    
    def wait_for_element_invisible(self, locator, timeout=None):
        """
        Wait for element to become invisible
        
        Args:
            locator (tuple): Element locator
            timeout (int): Custom timeout
            
        Returns:
            bool: True if element is invisible
        """
        timeout = timeout or self.timeout
        try:
            wait = WebDriverWait(self.driver, timeout)
            return wait.until(EC.invisibility_of_element_located(locator))
        except TimeoutException:
            raise TimeoutException(f"Element {locator} still visible after {timeout} seconds")
    
    def wait_for_alert(self, timeout=None):
        """
        Wait for alert to appear
        
        Args:
            timeout (int): Custom timeout
            
        Returns:
            Alert: The alert object
        """
        timeout = timeout or self.timeout
        try:
            wait = WebDriverWait(self.driver, timeout)
            return wait.until(EC.alert_is_present())
        except TimeoutException:
            raise TimeoutException(f"Alert not present after {timeout} seconds")
