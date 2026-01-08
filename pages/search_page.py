"""
Search Page Object - Contains methods and locators for Daraz search results page
"""
from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class SearchPage(BasePage):
    """Page Object for Daraz Search Results Page"""
    
    # ============================================================================
    # Locators
    # ============================================================================
    
    # Search elements
    SEARCH_BOX = (By.CSS_SELECTOR, "input[type='search']")
    SEARCH_RESULTS_CONTAINER = (By.CSS_SELECTOR, "div.products--products")
    PRODUCT_ITEMS = (By.CSS_SELECTOR, "div[data-qa-locator='product-item']")
    PRODUCT_TITLES = (By.CSS_SELECTOR, "div.title--wFj93")
    PRODUCT_PRICES = (By.CSS_SELECTOR, "span.currency--GVKjl")
    PRODUCT_IMAGES = (By.CSS_SELECTOR, "img[class*='image--WOyuZ']")
    
    # Filters
    FILTER_SIDEBAR = (By.CSS_SELECTOR, "div.facet-filter")
    CATEGORY_FILTER = (By.CSS_SELECTOR, "div[data-facet-name='Category']")
    BRAND_FILTER = (By.CSS_SELECTOR, "div[data-facet-name='Brand']")
    PRICE_FILTER = (By.CSS_SELECTOR, "div[data-facet-name='Price']")
    RATING_FILTER = (By.CSS_SELECTOR, "div[data-facet-name='Rating']")
    
    # Sort options
    SORT_DROPDOWN = (By.CSS_SELECTOR, "div.ant-select-selection-selected-value")
    SORT_OPTIONS = (By.CSS_SELECTOR, "li.ant-select-dropdown-menu-item")
    
    # Pagination
    PAGINATION = (By.CSS_SELECTOR, "ul.ant-pagination")
    NEXT_PAGE_BUTTON = (By.CSS_SELECTOR, "li.ant-pagination-next")
    PREV_PAGE_BUTTON = (By.CSS_SELECTOR, "li.ant-pagination-prev")
    PAGE_NUMBERS = (By.CSS_SELECTOR, "li.ant-pagination-item")
    
    # Results info
    RESULTS_COUNT = (By.CSS_SELECTOR, "div.title--U6Tpm")
    NO_RESULTS_MESSAGE = (By.CSS_SELECTOR, "div.empty-state")
    
    # ============================================================================
    # Methods
    # ============================================================================
    
    def __init__(self, driver):
        """Initialize Search Page"""
        super().__init__(driver)
    
    def is_loaded(self):
        """
        Check if search results page is loaded
        
        Returns:
            bool: True if loaded, False otherwise
        """
        return self.is_element_visible(self.SEARCH_RESULTS_CONTAINER, timeout=10)
    
    # Product Results
    def get_product_count(self):
        """
        Get count of products in search results
        
        Returns:
            int: Number of products
        """
        products = self.find_elements(self.PRODUCT_ITEMS)
        return len(products)
    
    def get_all_product_titles(self):
        """
        Get all product titles from search results
        
        Returns:
            list: List of product titles
        """
        self.wait_utils.wait_for_elements_present(self.PRODUCT_TITLES)
        titles = self.find_elements(self.PRODUCT_TITLES)
        return [title.text for title in titles if title.text]
    
    def get_all_product_prices(self):
        """
        Get all product prices from search results
        
        Returns:
            list: List of product prices
        """
        self.wait_utils.wait_for_elements_present(self.PRODUCT_PRICES)
        prices = self.find_elements(self.PRODUCT_PRICES)
        return [price.text for price in prices if price.text]
    
    def click_product_by_index(self, index=0):
        """
        Click on a product by index
        
        Args:
            index (int): Product index (0-based)
        """
        products = self.find_elements(self.PRODUCT_ITEMS)
        if 0 <= index < len(products):
            products[index].click()
            self.wait_for_page_load()
        else:
            raise IndexError(f"Product index {index} out of range")
    
    def click_product_by_name(self, product_name):
        """
        Click on a product by name
        
        Args:
            product_name (str): Partial or full product name
        """
        product_locator = (By.XPATH, f"//div[@class='title--wFj93'][contains(text(), '{product_name}')]")
        self.click(product_locator)
        self.wait_for_page_load()
    
    # Search Box
    def search_again(self, search_term):
        """
        Perform a new search from results page
        
        Args:
            search_term (str): New search term
        """
        self.send_keys(self.SEARCH_BOX, search_term)
        self.find_element(self.SEARCH_BOX).submit()
        self.wait_for_page_load()
    
    def get_current_search_query(self):
        """
        Get current search query from search box
        
        Returns:
            str: Current search query
        """
        return self.get_attribute(self.SEARCH_BOX, "value")
    
    # Filters
    def is_filter_sidebar_visible(self):
        """
        Check if filter sidebar is visible
        
        Returns:
            bool: True if visible, False otherwise
        """
        return self.is_element_visible(self.FILTER_SIDEBAR)
    
    def apply_category_filter(self, category_name):
        """
        Apply a category filter
        
        Args:
            category_name (str): Category name to filter
        """
        filter_locator = (By.XPATH, f"//span[contains(text(), '{category_name}')]")
        self.click(filter_locator)
        self.wait_for_page_load()
    
    def apply_brand_filter(self, brand_name):
        """
        Apply a brand filter
        
        Args:
            brand_name (str): Brand name to filter
        """
        filter_locator = (By.XPATH, f"//span[contains(text(), '{brand_name}')]")
        self.click(filter_locator)
        self.wait_for_page_load()
    
    # Sorting
    def sort_results(self, sort_option):
        """
        Sort search results
        
        Args:
            sort_option (str): Sort option (e.g., 'Price low to high', 'Best Match')
        """
        self.click(self.SORT_DROPDOWN)
        sort_item = (By.XPATH, f"//li[contains(text(), '{sort_option}')]")
        self.click(sort_item)
        self.wait_for_page_load()
    
    # Pagination
    def go_to_next_page(self):
        """Navigate to next page of results"""
        if self.is_element_visible(self.NEXT_PAGE_BUTTON):
            self.click(self.NEXT_PAGE_BUTTON)
            self.wait_for_page_load()
    
    def go_to_previous_page(self):
        """Navigate to previous page of results"""
        if self.is_element_visible(self.PREV_PAGE_BUTTON):
            self.click(self.PREV_PAGE_BUTTON)
            self.wait_for_page_load()
    
    def go_to_page_number(self, page_number):
        """
        Navigate to a specific page number
        
        Args:
            page_number (int): Page number to navigate to
        """
        page_locator = (By.XPATH, f"//a[contains(@class, 'ant-pagination-item-link')][text()='{page_number}']")
        self.click(page_locator)
        self.wait_for_page_load()
    
    def get_current_page_number(self):
        """
        Get current page number
        
        Returns:
            int: Current page number
        """
        active_page = (By.CSS_SELECTOR, "li.ant-pagination-item-active")
        if self.is_element_present(active_page):
            return int(self.get_text(active_page))
        return 1
    
    # Results Info
    def get_results_count_text(self):
        """
        Get results count text
        
        Returns:
            str: Results count text (e.g., "1-40 of 1000 results")
        """
        if self.is_element_visible(self.RESULTS_COUNT, timeout=5):
            return self.get_text(self.RESULTS_COUNT)
        return ""
    
    def has_no_results(self):
        """
        Check if there are no search results
        
        Returns:
            bool: True if no results, False otherwise
        """
        return self.is_element_visible(self.NO_RESULTS_MESSAGE, timeout=5)
    
    # Scrolling
    def scroll_to_load_more_products(self):
        """Scroll down to load more products (for infinite scroll)"""
        self.scroll_to_bottom()
        import time
        time.sleep(2)  # Wait for lazy loading
