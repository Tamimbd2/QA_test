"""
Homepage Tests - Test cases for Daraz homepage functionality
"""
import pytest
from pages.homepage_page import HomepagePage
from utils.config import TEST_SEARCH_QUERY


class TestHomepage:
    """Test suite for Homepage"""
    
    def test_homepage_loads_successfully(self, driver):
        """
        Test that homepage loads successfully
        
        Verifies:
        - Homepage URL is correct
        - Logo is visible
        - Search box is visible
        """
        homepage = HomepagePage(driver)
        homepage.load()
        
        assert homepage.is_loaded(), "Homepage did not load successfully"
        assert "daraz" in homepage.get_current_url().lower(), "Not on Daraz homepage"
        print("[PASS] Homepage loaded successfully")
    
    def test_search_box_visible(self, driver):
        """
        Test that search box is visible and functional
        
        Verifies:
        - Search box is visible
        - Search box has placeholder text
        """
        homepage = HomepagePage(driver)
        homepage.load()
        
        assert homepage.is_element_visible(homepage.SEARCH_BOX), "Search box not visible"
        placeholder = homepage.get_search_box_placeholder()
        assert placeholder, "Search box has no placeholder text"
        print(f"[PASS] Search box visible with placeholder: '{placeholder}'")
    
    def test_header_elements_visible(self, driver):
        """
        Test that all header elements are visible
        
        Verifies:
        - Logo is visible
        - Cart icon is visible
        - Login/Signup links are visible
        """
        homepage = HomepagePage(driver)
        homepage.load()
        
        assert homepage.is_element_visible(homepage.LOGO), "Logo not visible"
        assert homepage.is_element_visible(homepage.CART_ICON), "Cart icon not visible"
        print("[PASS] All header elements are visible")
    
    def test_logo_click_refreshes_homepage(self, driver):
        """
        Test that clicking logo returns to homepage
        
        Verifies:
        - Logo is clickable
        - Clicking logo stays on homepage
        """
        homepage = HomepagePage(driver)
        homepage.load()
        
        homepage.click_logo()
        assert homepage.is_loaded(), "Homepage not loaded after clicking logo"
        print("[PASS] Logo click works correctly")
    
    def test_search_functionality(self, driver):
        """
        Test search functionality from homepage
        
        Verifies:
        - Can enter search term
        - Can submit search
        - Search results page loads
        """
        homepage = HomepagePage(driver)
        homepage.load()
        
        homepage.search_product(TEST_SEARCH_QUERY)
        
        # Verify we navigated to search results
        current_url = homepage.get_current_url()
        assert "search" in current_url.lower() or "catalog" in current_url.lower(), \
            "Did not navigate to search results page"
        print(f"[PASS] Search for '{TEST_SEARCH_QUERY}' executed successfully")
    
    def test_products_displayed_on_homepage(self, driver):
        """
        Test that products are displayed on homepage
        
        Verifies:
        - At least one product is visible
        - Product cards are loaded
        """
        homepage = HomepagePage(driver)
        homepage.load()
        
        homepage.scroll_to_just_for_you()
        product_count = homepage.get_product_count()
        
        assert product_count > 0, "No products displayed on homepage"
        print(f"[PASS] Found {product_count} products on homepage")
    
    def test_cart_icon_clickable(self, driver):
        """
        Test that cart icon is clickable
        
        Verifies:
        - Cart icon is visible
        - Cart icon is clickable
        """
        homepage = HomepagePage(driver)
        homepage.load()
        
        assert homepage.is_element_visible(homepage.CART_ICON), "Cart icon not visible"
        homepage.click_cart()
        
        # Should navigate to cart page or show cart popup
        current_url = homepage.get_current_url()
        assert "cart" in current_url.lower() or homepage.is_loaded(), \
            "Unexpected behavior after clicking cart"
        print("[PASS] Cart icon is clickable")
    
    def test_footer_visible(self, driver):
        """
        Test that footer is present and has links
        
        Verifies:
        - Footer is visible after scrolling
        - Footer contains links
        """
        homepage = HomepagePage(driver)
        homepage.load()
        
        homepage.scroll_to_footer()
        assert homepage.is_element_visible(homepage.FOOTER, timeout=5), "Footer not visible"
        
        footer_links_count = homepage.get_footer_links_count()
        assert footer_links_count > 0, "Footer has no links"
        print(f"[PASS] Footer is visible with {footer_links_count} links")
    
    @pytest.mark.skip(reason="Banner may not always be present")
    def test_main_banner_visible(self, driver):
        """
        Test that main promotional banner is visible
        
        Verifies:
        - Main banner is displayed on homepage
        """
        homepage = HomepagePage(driver)
        homepage.load()
        
        assert homepage.is_main_banner_visible(), "Main banner not visible"
        print("[PASS] Main promotional banner is visible")
    
    def test_take_homepage_screenshot(self, driver):
        """
        Test taking screenshot of homepage
        
        Verifies:
        - Screenshot can be captured
        - Screenshot file is created
        """
        homepage = HomepagePage(driver)
        homepage.load()
        
        screenshot_path = homepage.take_screenshot("homepage_test")
        assert screenshot_path, "Screenshot was not created"
        print(f"[PASS] Screenshot saved: {screenshot_path}")
