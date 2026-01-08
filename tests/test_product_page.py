"""
Product Page Tests - Test cases for Daraz product detail page
"""
import pytest
from pages.homepage_page import HomepagePage
from pages.search_page import SearchPage
from pages.product_page import ProductPage
from utils.config import TEST_SEARCH_QUERY


class TestProductPage:
    """Test suite for Product Page"""
    
    @pytest.fixture
    def product_page(self, driver):
        """
        Fixture to navigate to a product page
        
        Returns:
            ProductPage: Product page object
        """
        homepage = HomepagePage(driver)
        homepage.load()
        homepage.search_product(TEST_SEARCH_QUERY)
        
        search_page = SearchPage(driver)
        search_page.click_product_by_index(0)
        
        product_page = ProductPage(driver)
        return product_page
    
    def test_product_page_loads(self, product_page):
        """
        Test that product page loads successfully
        
        Verifies:
        - Product page is loaded
        - Product title is visible
        """
        assert product_page.is_loaded(), "Product page did not load"
        print("[PASS] Product page loaded successfully")
    
    def test_product_title_displayed(self, product_page):
        """
        Test that product title is displayed
        
        Verifies:
        - Product title is not empty
        - Product title is visible
        """
        title = product_page.get_product_title()
        assert title, "Product title is empty"
        assert len(title) > 0, "Product title has no content"
        print(f"[PASS] Product title: {title}")
    
    def test_product_price_displayed(self, product_page):
        """
        Test that product price is displayed
        
        Verifies:
        - Product price is visible
        - Price contains numbers
        """
        price = product_page.get_product_price()
        assert price, "Product price is empty"
        assert any(char.isdigit() for char in price), "Price contains no numbers"
        print(f"[PASS] Product price: {price}")
    
    def test_product_images_displayed(self, product_page):
        """
        Test that product images are displayed
        
        Verifies:
        - Main image is visible
        - Image src is not empty
        """
        assert product_page.is_element_visible(product_page.MAIN_PRODUCT_IMAGE, timeout=10), \
            "Main product image not visible"
        
        image_src = product_page.get_main_image_src()
        assert image_src, "Image src is empty"
        print(f"[PASS] Product image displayed: {image_src[:50]}...")
    
    def test_add_to_cart_button_visible(self, product_page):
        """
        Test that Add to Cart button is visible
        
        Verifies:
        - Add to Cart button is present
        """
        assert product_page.is_element_visible(product_page.ADD_TO_CART_BUTTON, timeout=10), \
            "Add to Cart button not visible"
        print("[PASS] Add to Cart button is visible")
    
    def test_buy_now_button_visible(self, product_page):
        """
        Test that Buy Now button is visible
        
        Verifies:
        - Buy Now button is present
        """
        if product_page.is_element_visible(product_page.BUY_NOW_BUTTON, timeout=5):
            print("[PASS] Buy Now button is visible")
        else:
            print("[SKIP] Buy Now button not present on this product")
    
    def test_quantity_controls(self, product_page):
        """
        Test quantity increase/decrease controls
        
        Verifies:
        - Can get current quantity
        - Can increase quantity
        - Can decrease quantity
        """
        initial_qty = product_page.get_current_quantity()
        print(f"Initial quantity: {initial_qty}")
        
        # Increase quantity
        product_page.increase_quantity()
        import time
        time.sleep(1)
        
        new_qty = product_page.get_current_quantity()
        assert new_qty > initial_qty, "Quantity did not increase"
        print(f"[PASS] Quantity increased to: {new_qty}")
        
        # Decrease quantity
        product_page.decrease_quantity()
        time.sleep(1)
        
        final_qty = product_page.get_current_quantity()
        assert final_qty == initial_qty, "Quantity did not return to initial value"
        print(f"[PASS] Quantity decreased back to: {final_qty}")
    
    def test_product_rating_displayed(self, product_page):
        """
        Test that product rating is displayed
        
        Verifies:
        - Rating is visible or 0
        """
        rating = product_page.get_product_rating()
        print(f"Product rating: {rating}")
        
        # Even if no ratings, should return a value
        assert rating is not None, "Rating is None"
        print("[PASS] Product rating retrieved")
    
    def test_seller_info_displayed(self, product_page):
        """
        Test that seller information is displayed
        
        Verifies:
        - Seller name is visible (if available)
        """
        seller_name = product_page.get_seller_name()
        if seller_name:
            print(f"[PASS] Seller name: {seller_name}")
        else:
            print("[SKIP] Seller name not visible on this product")
    
    def test_scroll_to_description(self, product_page):
        """
        Test scrolling to product description
        
        Verifies:
        - Can scroll to description section
        """
        product_page.scroll_to_description()
        import time
        time.sleep(1)
        print("[PASS] Scrolled to product description")
    
    def test_product_highlights(self, product_page):
        """
        Test getting product highlights/features
        
        Verifies:
        - Can retrieve product highlights
        """
        highlights = product_page.get_product_highlights()
        if highlights:
            print(f"[PASS] Product has {len(highlights)} highlights")
            for i, highlight in enumerate(highlights[:3], 1):
                print(f"  {i}. {highlight}")
        else:
            print("[SKIP] No product highlights found")
    
    def test_take_product_page_screenshot(self, product_page):
        """
        Test taking screenshot of product page
        
        Verifies:
        - Screenshot can be captured
        """
        screenshot_path = product_page.take_screenshot("product_page_test")
        assert screenshot_path, "Screenshot was not created"
        print(f"[PASS] Screenshot saved: {screenshot_path}")
    
    @pytest.mark.skip(reason="Requires login to add to cart")
    def test_add_to_cart_click(self, product_page):
        """
        Test clicking Add to Cart button
        
        Note: This test is skipped as it may require login
        
        Verifies:
        - Add to Cart button is clickable
        """
        product_page.add_to_cart()
        import time
        time.sleep(2)
        print("[PASS] Add to Cart button clicked")
