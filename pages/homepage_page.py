"""
Homepage Page Object - Contains methods and locators for Daraz homepage
"""
from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from utils.config import HOMEPAGE_URL


class HomepagePage(BasePage):
    """Page Object for Daraz Homepage"""
    
    # ============================================================================
    # Locators
    # ============================================================================
    
    # Search elements
    SEARCH_BOX = (By.CSS_SELECTOR, "input[type='search']")
    SEARCH_BUTTON = (By.CSS_SELECTOR, "button.search-box__button--1oH7")
    
    # Header elements
    LOGO = (By.CSS_SELECTOR, "a.lzd-logo-anchor")
    LOGIN_LINK = (By.CSS_SELECTOR, "a[href*='login']")
    SIGNUP_LINK = (By.CSS_SELECTOR, "a[href*='signup']")
    CART_ICON = (By.CSS_SELECTOR, "a[href*='cart']")
    WISHLIST_ICON = (By.CSS_SELECTOR, "a[href*='wishlist']")
    
    # Navigation menu
    CATEGORIES_MENU = (By.CSS_SELECTOR, "div.lzd-menu-labels")
    CATEGORY_ITEMS = (By.CSS_SELECTOR, "li.lzd-site-menu-sub-item")
    
    # Banner and promotions
    MAIN_BANNER = (By.CSS_SELECTOR, "div.lzd-banner")
    FLASH_SALE_BANNER = (By.CSS_SELECTOR, "div[data-spm='flash_sale']")
    
    # Product sections
    JUST_FOR_YOU_SECTION = (By.CSS_SELECTOR, "div[data-spm='just_for_you']")
    PRODUCT_CARDS = (By.CSS_SELECTOR, "div.gridItem--Yd0sa")
    
    # Footer
    FOOTER = (By.CSS_SELECTOR, "footer")
    FOOTER_LINKS = (By.CSS_SELECTOR, "footer a")
    
    # ============================================================================
    # Methods
    # ============================================================================
    
    def __init__(self, driver):
        """Initialize Homepage"""
        super().__init__(driver)
    
    def load(self):
        """Load the homepage"""
        self.navigate_to(HOMEPAGE_URL)
        self.wait_for_page_load()
    
    def is_loaded(self):
        """
        Check if homepage is loaded
        
        Returns:
            bool: True if loaded, False otherwise
        """
        return self.is_element_visible(self.LOGO) and self.is_element_visible(self.SEARCH_BOX)
    
    # Search functionality
    def search_product(self, search_term):
        """
        Search for a product
        
        Args:
            search_term (str): Product name to search
        """
        self.send_keys(self.SEARCH_BOX, search_term)
        self.click(self.SEARCH_BUTTON)
        self.wait_for_page_load()
    
    def get_search_box_placeholder(self):
        """
        Get search box placeholder text
        
        Returns:
            str: Placeholder text
        """
        return self.get_attribute(self.SEARCH_BOX, "placeholder")
    
    # Header elements
    def click_logo(self):
        """Click on Daraz logo"""
        self.click(self.LOGO)
    
    def click_login(self):
        """Click on login link"""
        self.click(self.LOGIN_LINK)
    
    def click_signup(self):
        """Click on signup link"""
        self.click(self.SIGNUP_LINK)
    
    def click_cart(self):
        """Click on shopping cart icon"""
        self.click(self.CART_ICON)
    
    def click_wishlist(self):
        """Click on wishlist icon"""
        self.click(self.WISHLIST_ICON)
    
    def get_cart_count(self):
        """
        Get number of items in cart
        
        Returns:
            int: Cart item count
        """
        try:
            cart_badge = (By.CSS_SELECTOR, "span.cart-badge")
            count_text = self.get_text(cart_badge)
            return int(count_text) if count_text else 0
        except:
            return 0
    
    # Categories
    def hover_over_category(self, category_name):
        """
        Hover over a category in the menu
        
        Args:
            category_name (str): Category name
        """
        category_locator = (By.XPATH, f"//span[contains(text(), '{category_name}')]")
        self.hover_over_element(category_locator)
    
    def get_all_categories(self):
        """
        Get list of all main categories
        
        Returns:
            list: List of category names
        """
        categories = self.find_elements(self.CATEGORY_ITEMS)
        return [cat.text for cat in categories if cat.text]
    
    # Products
    def get_product_count(self):
        """
        Get count of products displayed on homepage
        
        Returns:
            int: Number of products
        """
        products = self.find_elements(self.PRODUCT_CARDS)
        return len(products)
    
    def click_first_product(self):
        """Click on the first product card"""
        products = self.find_elements(self.PRODUCT_CARDS)
        if products:
            products[0].click()
            self.wait_for_page_load()
    
    def scroll_to_just_for_you(self):
        """Scroll to 'Just For You' section"""
        self.scroll_to_element(self.JUST_FOR_YOU_SECTION)
    
    # Banner checks
    def is_main_banner_visible(self):
        """
        Check if main banner is visible
        
        Returns:
            bool: True if visible, False otherwise
        """
        return self.is_element_visible(self.MAIN_BANNER, timeout=5)
    
    def is_flash_sale_visible(self):
        """
        Check if flash sale banner is visible
        
        Returns:
            bool: True if visible, False otherwise
        """
        return self.is_element_visible(self.FLASH_SALE_BANNER, timeout=5)
    
    # Footer
    def scroll_to_footer(self):
        """Scroll to footer"""
        self.scroll_to_element(self.FOOTER)
    
    def get_footer_links_count(self):
        """
        Get count of footer links
        
        Returns:
            int: Number of footer links
        """
        links = self.find_elements(self.FOOTER_LINKS)
        return len(links)
