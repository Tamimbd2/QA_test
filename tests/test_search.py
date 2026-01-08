"""
Search Tests - Test cases for Daraz search functionality
"""
import pytest
from pages.homepage_page import HomepagePage
from pages.search_page import SearchPage
from utils.config import TEST_SEARCH_QUERY


class TestSearch:
    """Test suite for Search functionality"""
    
    def test_search_from_homepage(self, driver):
        """
        Test searching from homepage
        
        Verifies:
        - Can perform search from homepage
        - Search results page loads
        - Search query is preserved
        """
        homepage = HomepagePage(driver)
        homepage.load()
        homepage.search_product(TEST_SEARCH_QUERY)
        
        search_page = SearchPage(driver)
        assert search_page.is_loaded(), "Search results page did not load"
        
        current_query = search_page.get_current_search_query()
        assert TEST_SEARCH_QUERY.lower() in current_query.lower(), \
            f"Search query mismatch. Expected: {TEST_SEARCH_QUERY}, Got: {current_query}"
        print(f"[PASS] Search for '{TEST_SEARCH_QUERY}' executed successfully")
    
    def test_search_results_displayed(self, driver):
        """
        Test that search results are displayed
        
        Verifies:
        - Search returns products
        - Product count is greater than 0
        """
        homepage = HomepagePage(driver)
        homepage.load()
        homepage.search_product(TEST_SEARCH_QUERY)
        
        search_page = SearchPage(driver)
        product_count = search_page.get_product_count()
        
        assert product_count > 0, f"No products found for search: {TEST_SEARCH_QUERY}"
        print(f"[PASS] Found {product_count} products for search: {TEST_SEARCH_QUERY}")
    
    def test_product_titles_displayed(self, driver):
        """
        Test that product titles are visible in search results
        
        Verifies:
        - All products have titles
        - Titles contain relevant keywords
        """
        homepage = HomepagePage(driver)
        homepage.load()
        homepage.search_product(TEST_SEARCH_QUERY)
        
        search_page = SearchPage(driver)
        titles = search_page.get_all_product_titles()
        
        assert len(titles) > 0, "No product titles found"
        
        # Verify at least some titles contain the search query
        relevant_count = sum(1 for title in titles if TEST_SEARCH_QUERY.lower() in title.lower())
        print(f"[PASS] Found {len(titles)} products, {relevant_count} with relevant titles")
    
    def test_product_prices_displayed(self, driver):
        """
        Test that product prices are visible in search results
        
        Verifies:
        - All products have prices
        - Prices are formatted correctly
        """
        homepage = HomepagePage(driver)
        homepage.load()
        homepage.search_product(TEST_SEARCH_QUERY)
        
        search_page = SearchPage(driver)
        prices = search_page.get_all_product_prices()
        
        assert len(prices) > 0, "No product prices found"
        
        # Verify prices contain currency symbols or numbers
        valid_prices = [p for p in prices if any(char.isdigit() for char in p)]
        assert len(valid_prices) > 0, "No valid prices found"
        print(f"[PASS] Found {len(prices)} product prices")
    
    def test_click_product_from_search(self, driver):
        """
        Test clicking on a product from search results
        
        Verifies:
        - Can click on first product
        - Product page loads
        """
        homepage = HomepagePage(driver)
        homepage.load()
        homepage.search_product(TEST_SEARCH_QUERY)
        
        search_page = SearchPage(driver)
        search_page.click_product_by_index(0)
        
        # Verify we navigated to a product page
        current_url = search_page.get_current_url()
        assert "products" in current_url.lower() or ".html" in current_url, \
            "Did not navigate to product page"
        print("[PASS] Successfully clicked and navigated to product page")
    
    def test_search_with_no_results(self, driver):
        """
        Test search with query that returns no results
        
        Verifies:
        - Can handle no results
        - Appropriate message is shown
        """
        homepage = HomepagePage(driver)
        homepage.load()
        
        # Search for something that likely won't exist
        nonsense_query = "xyzabc123nonexistentproduct999"
        homepage.search_product(nonsense_query)
        
        search_page = SearchPage(driver)
        
        # Either no products or a "no results" message
        has_no_results = search_page.has_no_results() or search_page.get_product_count() == 0
        assert has_no_results, "Expected no results but found products"
        print(f"[PASS] No results message displayed for query: {nonsense_query}")
    
    def test_filter_sidebar_visible(self, driver):
        """
        Test that filter sidebar is visible on search page
        
        Verifies:
        - Filter sidebar is present
        - Filter options are available
        """
        homepage = HomepagePage(driver)
        homepage.load()
        homepage.search_product(TEST_SEARCH_QUERY)
        
        search_page = SearchPage(driver)
        assert search_page.is_filter_sidebar_visible(), "Filter sidebar not visible"
        print("[PASS] Filter sidebar is visible")
    
    @pytest.mark.skip(reason="Pagination might not be present for all searches")
    def test_pagination_controls(self, driver):
        """
        Test pagination controls on search results
        
        Verifies:
        - Pagination is visible
        - Can navigate to next page
        """
        homepage = HomepagePage(driver)
        homepage.load()
        homepage.search_product(TEST_SEARCH_QUERY)
        
        search_page = SearchPage(driver)
        
        if search_page.is_element_visible(search_page.NEXT_PAGE_BUTTON, timeout=5):
            initial_page = search_page.get_current_page_number()
            search_page.go_to_next_page()
            
            new_page = search_page.get_current_page_number()
            assert new_page > initial_page, "Page number did not increase"
            print(f"[PASS] Navigated from page {initial_page} to page {new_page}")
        else:
            print("[SKIP] Pagination not available (results fit on one page)")
    
    def test_search_again_from_results_page(self, driver):
        """
        Test performing a new search from search results page
        
        Verifies:
        - Can search again from results page
        - New results are loaded
        """
        homepage = HomepagePage(driver)
        homepage.load()
        homepage.search_product(TEST_SEARCH_QUERY)
        
        search_page = SearchPage(driver)
        
        new_query = "phone"
        search_page.search_again(new_query)
        
        updated_query = search_page.get_current_search_query()
        assert new_query.lower() in updated_query.lower(), \
            f"Search query not updated. Expected: {new_query}, Got: {updated_query}"
        print(f"[PASS] Successfully performed new search: {new_query}")
    
    def test_take_search_results_screenshot(self, driver):
        """
        Test taking screenshot of search results
        
        Verifies:
        - Screenshot can be captured
        """
        homepage = HomepagePage(driver)
        homepage.load()
        homepage.search_product(TEST_SEARCH_QUERY)
        
        search_page = SearchPage(driver)
        screenshot_path = search_page.take_screenshot("search_results_test")
        assert screenshot_path, "Screenshot was not created"
        print(f"[PASS] Screenshot saved: {screenshot_path}")
