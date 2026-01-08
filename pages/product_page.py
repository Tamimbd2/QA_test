"""
Product Page Object - Contains methods and locators for Daraz product detail page
"""
from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class ProductPage(BasePage):
    """Page Object for Daraz Product Detail Page"""
    
    # ============================================================================
    # Locators
    # ============================================================================
    
    # Product Info
    PRODUCT_TITLE = (By.CSS_SELECTOR, "h1.pdp-mod-product-badge-title")
    PRODUCT_PRICE = (By.CSS_SELECTOR, "span.pdp-price_type_normal")
    ORIGINAL_PRICE = (By.CSS_SELECTOR, "span.pdp-price_type_deleted")
    DISCOUNT_LABEL = (By.CSS_SELECTOR, "span.pdp-product-price__discount")
    PRODUCT_RATING = (By.CSS_SELECTOR, "span.score-average")
    RATINGS_COUNT = (By.CSS_SELECTOR, "span.count")
    PRODUCT_BRAND = (By.CSS_SELECTOR, "a.pdp-product-brand__brand-link")
    
    # Product Images
    MAIN_PRODUCT_IMAGE = (By.CSS_SELECTOR, "img.pdp-mod-common-image")
    IMAGE_THUMBNAILS = (By.CSS_SELECTOR, "img.item-gallery__thumbnail-image")
    IMAGE_GALLERY = (By.CSS_SELECTOR, "div.item-gallery")
    
    # Product Actions
    ADD_TO_CART_BUTTON = (By.CSS_SELECTOR, "button.add-to-cart-buy-now-btn")
    BUY_NOW_BUTTON = (By.CSS_SELECTOR, "button.buy-now-btn")
    ADD_TO_WISHLIST_BUTTON = (By.CSS_SELECTOR, "div.follow-button")
    QUANTITY_INPUT = (By.CSS_SELECTOR, "input.quantity-input__input")
    QUANTITY_INCREASE = (By.CSS_SELECTOR, "button.plus")
    QUANTITY_DECREASE = (By.CSS_SELECTOR, "button.minus")
    
    # Product Details
    PRODUCT_HIGHLIGHTS = (By.CSS_SELECTOR, "ul.highlight-list li")
    PRODUCT_DESCRIPTION = (By.CSS_SELECTOR, "div.html-content")
    SPECIFICATIONS = (By.CSS_SELECTOR, "div.product-specifications")
    SPEC_ITEMS = (By.CSS_SELECTOR, "div.specification-item")
    
    # Variants (Size, Color, etc.)
    SIZE_OPTIONS = (By.CSS_SELECTOR, "div[data-module='sku-selector'] span")
    COLOR_OPTIONS = (By.CSS_SELECTOR, "div[data-module='sku-selector'] img")
    SELECTED_VARIANT = (By.CSS_SELECTOR, "div.sku-prop__selected")
    
    # Seller Info
    SELLER_NAME = (By.CSS_SELECTOR, "a.seller-name__detail-name")
    SELLER_RATING = (By.CSS_SELECTOR, "span.seller-name__rating")
    CHAT_NOW_BUTTON = (By.CSS_SELECTOR, "button.chat-now")
    STORE_LINK = (By.CSS_SELECTOR, "a.seller-name__detail-link")
    
    # Reviews
    REVIEWS_SECTION = (By.CSS_SELECTOR, "div.mod-reviews")
    REVIEW_ITEMS = (By.CSS_SELECTOR, "div.item")
    VIEW_ALL_REVIEWS_BUTTON = (By.CSS_SELECTOR, "a.mod-reviews-show-more")
    
    # Delivery Info
    DELIVERY_OPTIONS = (By.CSS_SELECTOR, "div.delivery-option-item")
    DELIVERY_LOCATION_INPUT = (By.CSS_SELECTOR, "input.location-to-input")
    
    # Related Products
    RELATED_PRODUCTS = (By.CSS_SELECTOR, "div.recommend-items")
    RELATED_PRODUCT_ITEMS = (By.CSS_SELECTOR, "div.recommend-item")
    
    # ============================================================================
    # Methods
    # ============================================================================
    
    def __init__(self, driver):
        """Initialize Product Page"""
        super().__init__(driver)
    
    def is_loaded(self):
        """
        Check if product page is loaded
        
        Returns:
            bool: True if loaded, False otherwise
        """
        return self.is_element_visible(self.PRODUCT_TITLE, timeout=10)
    
    # Product Information
    def get_product_title(self):
        """
        Get product title
        
        Returns:
            str: Product title
        """
        return self.get_text(self.PRODUCT_TITLE)
    
    def get_product_price(self):
        """
        Get current product price
        
        Returns:
            str: Product price
        """
        return self.get_text(self.PRODUCT_PRICE)
    
    def get_original_price(self):
        """
        Get original price (if discounted)
        
        Returns:
            str: Original price or empty string
        """
        if self.is_element_visible(self.ORIGINAL_PRICE, timeout=3):
            return self.get_text(self.ORIGINAL_PRICE)
        return ""
    
    def get_discount_percentage(self):
        """
        Get discount percentage
        
        Returns:
            str: Discount percentage or empty string
        """
        if self.is_element_visible(self.DISCOUNT_LABEL, timeout=3):
            return self.get_text(self.DISCOUNT_LABEL)
        return ""
    
    def get_product_rating(self):
        """
        Get product rating
        
        Returns:
            str: Product rating score
        """
        if self.is_element_visible(self.PRODUCT_RATING, timeout=3):
            return self.get_text(self.PRODUCT_RATING)
        return "0"
    
    def get_ratings_count(self):
        """
        Get number of ratings
        
        Returns:
            str: Ratings count
        """
        if self.is_element_visible(self.RATINGS_COUNT, timeout=3):
            return self.get_text(self.RATINGS_COUNT)
        return "0"
    
    def get_product_brand(self):
        """
        Get product brand name
        
        Returns:
            str: Brand name
        """
        if self.is_element_visible(self.PRODUCT_BRAND, timeout=3):
            return self.get_text(self.PRODUCT_BRAND)
        return ""
    
    # Product Actions
    def add_to_cart(self):
        """Click Add to Cart button"""
        self.click(self.ADD_TO_CART_BUTTON)
    
    def buy_now(self):
        """Click Buy Now button"""
        self.click(self.BUY_NOW_BUTTON)
    
    def add_to_wishlist(self):
        """Click Add to Wishlist button"""
        self.click(self.ADD_TO_WISHLIST_BUTTON)
    
    def set_quantity(self, quantity):
        """
        Set product quantity
        
        Args:
            quantity (int): Desired quantity
        """
        current_qty = int(self.get_attribute(self.QUANTITY_INPUT, "value"))
        
        if quantity > current_qty:
            clicks_needed = quantity - current_qty
            for _ in range(clicks_needed):
                self.click(self.QUANTITY_INCREASE)
        elif quantity < current_qty:
            clicks_needed = current_qty - quantity
            for _ in range(clicks_needed):
                self.click(self.QUANTITY_DECREASE)
    
    def increase_quantity(self):
        """Increase product quantity by 1"""
        self.click(self.QUANTITY_INCREASE)
    
    def decrease_quantity(self):
        """Decrease product quantity by 1"""
        self.click(self.QUANTITY_DECREASE)
    
    def get_current_quantity(self):
        """
        Get current selected quantity
        
        Returns:
            int: Current quantity
        """
        qty_text = self.get_attribute(self.QUANTITY_INPUT, "value")
        return int(qty_text) if qty_text else 1
    
    # Product Variants
    def select_size(self, size):
        """
        Select a size variant
        
        Args:
            size (str): Size to select
        """
        size_locator = (By.XPATH, f"//span[contains(text(), '{size}')][@class*='sku-variable-name']")
        self.click(size_locator)
    
    def select_color(self, color_name):
        """
        Select a color variant
        
        Args:
            color_name (str): Color name
        """
        color_locator = (By.XPATH, f"//img[@alt='{color_name}']")
        self.click(color_locator)
    
    # Product Details
    def get_product_highlights(self):
        """
        Get product highlights/features
        
        Returns:
            list: List of product highlights
        """
        if self.is_element_visible(self.PRODUCT_HIGHLIGHTS, timeout=5):
            highlights = self.find_elements(self.PRODUCT_HIGHLIGHTS)
            return [h.text for h in highlights if h.text]
        return []
    
    def get_product_description(self):
        """
        Get product description
        
        Returns:
            str: Product description
        """
        if self.is_element_visible(self.PRODUCT_DESCRIPTION, timeout=5):
            return self.get_text(self.PRODUCT_DESCRIPTION)
        return ""
    
    def scroll_to_description(self):
        """Scroll to product description section"""
        if self.is_element_present(self.PRODUCT_DESCRIPTION):
            self.scroll_to_element(self.PRODUCT_DESCRIPTION)
    
    def scroll_to_reviews(self):
        """Scroll to reviews section"""
        if self.is_element_present(self.REVIEWS_SECTION):
            self.scroll_to_element(self.REVIEWS_SECTION)
    
    # Images
    def click_image_thumbnail(self, index=0):
        """
        Click on an image thumbnail
        
        Args:
            index (int): Thumbnail index (0-based)
        """
        thumbnails = self.find_elements(self.IMAGE_THUMBNAILS)
        if 0 <= index < len(thumbnails):
            thumbnails[index].click()
    
    def get_main_image_src(self):
        """
        Get main product image source URL
        
        Returns:
            str: Image source URL
        """
        return self.get_attribute(self.MAIN_PRODUCT_IMAGE, "src")
    
    # Seller Info
    def get_seller_name(self):
        """
        Get seller name
        
        Returns:
            str: Seller name
        """
        if self.is_element_visible(self.SELLER_NAME, timeout=5):
            return self.get_text(self.SELLER_NAME)
        return ""
    
    def click_seller_store(self):
        """Click on seller store link"""
        if self.is_element_visible(self.STORE_LINK, timeout=5):
            self.click(self.STORE_LINK)
    
    def click_chat_now(self):
        """Click Chat Now button to contact seller"""
        if self.is_element_visible(self.CHAT_NOW_BUTTON, timeout=5):
            self.click(self.CHAT_NOW_BUTTON)
    
    # Reviews
    def get_review_count(self):
        """
        Get number of reviews visible on page
        
        Returns:
            int: Number of reviews
        """
        if self.is_element_visible(self.REVIEW_ITEMS, timeout=5):
            reviews = self.find_elements(self.REVIEW_ITEMS)
            return len(reviews)
        return 0
    
    def click_view_all_reviews(self):
        """Click View All Reviews button"""
        if self.is_element_visible(self.VIEW_ALL_REVIEWS_BUTTON, timeout=5):
            self.click(self.VIEW_ALL_REVIEWS_BUTTON)
