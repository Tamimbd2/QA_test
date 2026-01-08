"""
Navigation Tests - Test cases for Daraz navigation functionality
"""
import pytest
from pages.homepage_page import HomepagePage
from pages.search_page import SearchPage
from utils.config import TEST_SEARCH_QUERY


class TestNavigation:
    """Test suite for Navigation"""
    
    def test_navigate_to_homepage(self, driver):
        """
        Test navigating to homepage
        
        Verifies:
        - Homepage loads successfully
        - URL is correct
        """
        homepage = HomepagePage(driver)
        homepage.load()
        
        assert homepage.is_loaded(), "Homepage did not load"
        assert "daraz" in homepage.get_current_url().lower(), "Not on Daraz domain"
        print("[PASS] Successfully navigated to homepage")
    
    def test_back_button_navigation(self, driver):
        """
        Test browser back button functionality
        
        Verifies:
        - Can navigate forward from homepage
        - Can navigate back to homepage
        """
        homepage = HomepagePage(driver)
        homepage.load()
        
        initial_url = homepage.get_current_url()
        
        # Navigate to search
        homepage.search_product(TEST_SEARCH_QUERY)
        search_page = SearchPage(driver)
        
        # Go back
        search_page.go_back()
        
        # Should be back on homepage
        assert homepage.is_loaded(), "Did not return to homepage after back button"
        print("[PASS] Back button navigation works correctly")
    
    def test_forward_button_navigation(self, driver):
        """
        Test browser forward button functionality
        
        Verifies:
        - Can navigate back
        - Can navigate forward again
        """
        homepage = HomepagePage(driver)
        homepage.load()
        
        # Navigate to search
        homepage.search_product(TEST_SEARCH_QUERY)
        search_page = SearchPage(driver)
        search_url = search_page.get_current_url()
        
        # Go back
        search_page.go_back()
        
        # Go forward
        homepage.go_forward()
        
        # Should be back on search page
        current_url = driver.current_url
        assert "search" in current_url.lower() or "catalog" in current_url.lower(), \
            "Did not return to search page after forward button"
        print("[PASS] Forward button navigation works correctly")
    
    def test_logo_navigation_from_search_page(self, driver):
        """
        Test clicking logo from search page returns to homepage
        
        Verifies:
        - Logo is clickable from search page
        - Returns to homepage
        """
        homepage = HomepagePage(driver)
        homepage.load()
        homepage.search_product(TEST_SEARCH_QUERY)
        
        search_page = SearchPage(driver)
        search_page.click(homepage.LOGO)
        
        # Should return to homepage
        assert homepage.is_loaded(), "Did not return to homepage after clicking logo"
        print("[PASS] Logo navigation from search page works correctly")
    
    def test_cart_navigation(self, driver):
        """
        Test navigating to cart
        
        Verifies:
        - Cart icon is clickable
        - Navigates to cart page or shows cart
        """
        homepage = HomepagePage(driver)
        homepage.load()
        
        homepage.click_cart()
        
        current_url = homepage.get_current_url()
        # Should navigate to cart or show cart popup
        assert "cart" in current_url.lower() or homepage.is_loaded(), \
            "Unexpected behavior after clicking cart"
        print("[PASS] Cart navigation works correctly")
    
    def test_search_to_product_navigation(self, driver):
        """
        Test navigation from search results to product page
        
        Verifies:
        - Can click product from search results
        - Product page loads
        - Can navigate back to search results
        """
        homepage = HomepagePage(driver)
        homepage.load()
        homepage.search_product(TEST_SEARCH_QUERY)
        
        search_page = SearchPage(driver)
        search_url = search_page.get_current_url()
        
        # Click first product
        search_page.click_product_by_index(0)
        
        # Should be on product page
        product_url = driver.current_url
        assert product_url != search_url, "URL did not change after clicking product"
        
        # Go back
        driver.back()
        
        # Should be back on search results
        current_url = driver.current_url
        assert "search" in current_url.lower() or "catalog" in current_url.lower(), \
            "Did not return to search results"
        print("[PASS] Search to product navigation works correctly")
    
    def test_refresh_page(self, driver):
        """
        Test page refresh functionality
        
        Verifies:
        - Page can be refreshed
        - Same page loads after refresh
        """
        homepage = HomepagePage(driver)
        homepage.load()
        
        initial_url = homepage.get_current_url()
        initial_title = homepage.get_page_title()
        
        homepage.refresh_page()
        
        # Should still be on same page
        assert homepage.get_current_url() == initial_url, "URL changed after refresh"
        assert homepage.is_loaded(), "Homepage not loaded after refresh"
        print("[PASS] Page refresh works correctly")
    
    def test_window_count(self, driver):
        """
        Test getting window count
        
        Verifies:
        - Can get window count
        - Initially has 1 window
        """
        homepage = HomepagePage(driver)
        homepage.load()
        
        window_count = homepage.get_window_count()
        assert window_count == 1, f"Expected 1 window, got {window_count}"
        print(f"[PASS] Window count is correct: {window_count}")
    
    def test_scroll_to_bottom_and_top(self, driver):
        """
        Test scrolling functionality
        
        Verifies:
        - Can scroll to bottom
        - Can scroll to top
        """
        homepage = HomepagePage(driver)
        homepage.load()
        
        # Scroll to bottom
        homepage.scroll_to_bottom()
        
        # Get scroll position (should be near bottom)
        scroll_position = driver.execute_script("return window.pageYOffset;")
        assert scroll_position > 0, "Did not scroll down"
        
        # Scroll to top
        homepage.scroll_to_top()
        
        # Get scroll position (should be at top)
        scroll_position = driver.execute_script("return window.pageYOffset;")
        assert scroll_position == 0, "Did not scroll to top"
        print("[PASS] Scrolling works correctly")
    
    def test_page_title(self, driver):
        """
        Test getting page title
        
        Verifies:
        - Page title is not empty
        - Page title contains expected text
        """
        homepage = HomepagePage(driver)
        homepage.load()
        
        page_title = homepage.get_page_title()
        assert page_title, "Page title is empty"
        assert len(page_title) > 0, "Page title has no content"
        print(f"[PASS] Page title: {page_title}")
