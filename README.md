# Daraz Selenium Test Automation Framework

A professional Selenium test automation framework for testing [Daraz.pk](https://www.daraz.pk) e-commerce website using the **Page Object Model (POM)** design pattern.

## 📋 Features

- ✅ **Page Object Model (POM)** design pattern
- ✅ **Pytest** testing framework
- ✅ **Automatic WebDriver management** with webdriver-manager
- ✅ **Multi-browser support** (Chrome, Firefox, Edge)
- ✅ **Automatic screenshot on test failure**
- ✅ **Configurable test settings**
- ✅ **Comprehensive wait utilities**
- ✅ **HTML test reports**
- ✅ **Organized project structure**

## 🗂️ Project Structure

```
daraz_selenium_project/
│
├── tests/                      # Test cases
│   ├── conftest.py            # Pytest configuration
│   ├── test_homepage.py       # Homepage tests
│   ├── test_search.py         # Search functionality tests
│   ├── test_navigation.py     # Navigation tests
│   └── test_product_page.py   # Product page tests
│
├── pages/                      # Page Objects
│   ├── base_page.py           # Base page with common methods
│   ├── homepage_page.py       # Homepage page object
│   ├── search_page.py         # Search page object
│   └── product_page.py        # Product page object
│
├── utils/                      # Utilities
│   ├── driver_factory.py      # WebDriver factory
│   ├── config.py              # Configuration settings
│   └── wait_utils.py          # Wait utilities
│
├── screenshots/                # Test screenshots
│
├── reports/                    # Test reports
│
├── requirements.txt            # Python dependencies
└── README.md                   # This file
```

## 🚀 Installation

### Prerequisites
- Python 3.8 or higher
- Chrome/Firefox/Edge browser installed

### Setup Steps

1. **Navigate to project directory:**
   ```bash
   cd daraz_selenium_project
   ```

2. **Install dependencies:**
   ```bash
   python -m pip install -r requirements.txt
   ```

3. **Verify installation:**
   ```bash
   pytest --version
   ```

## 💻 Running Tests

### Run all tests:
```bash
pytest tests/
```

### Run specific test file:
```bash
pytest tests/test_homepage.py
```

### Run specific test:
```bash
pytest tests/test_homepage.py::TestHomepage::test_homepage_loads_successfully
```

### Run with verbose output:
```bash
pytest tests/ -v
```

### Run with detailed output:
```bash
pytest tests/ -v -s
```

### Run tests in parallel:
```bash
pytest tests/ -n auto
```

### Generate HTML report:
```bash
pytest tests/ --html=reports/report.html --self-contained-html
```

### Run only smoke tests:
```bash
pytest tests/ -m smoke
```

### Skip slow tests:
```bash
pytest tests/ -m "not slow"
```

## ⚙️ Configuration

Edit `utils/config.py` to customize:

```python
# Browser selection
BROWSER = "chrome"  # Options: chrome, firefox, edge

# Headless mode
HEADLESS = False  # Set to True for headless execution

# Timeouts
IMPLICIT_WAIT = 10  # seconds
EXPLICIT_WAIT = 20  # seconds
PAGE_LOAD_TIMEOUT = 30  # seconds

# Test data
TEST_SEARCH_QUERY = "laptop"

# Screenshots
SCREENSHOT_ON_FAILURE = True
```

## 📝 Writing Tests

### Example Test

```python
import pytest
from pages.homepage_page import HomepagePage

class TestExample:
    def test_example(self, driver):
        """Example test case"""
        homepage = HomepagePage(driver)
        homepage.load()
        
        assert homepage.is_loaded(), "Homepage not loaded"
        homepage.search_product("laptop")
```

### Using Page Objects

```python
# Initialize page object
homepage = HomepagePage(driver)

# Navigate to page
homepage.load()

# Interact with elements
homepage.search_product("laptop")
homepage.click_cart()

# Verify elements
assert homepage.is_element_visible(homepage.LOGO)

# Get information
title = homepage.get_page_title()
```

## 🧪 Test Coverage

### Homepage Tests (`test_homepage.py`)
- ✅ Homepage loads successfully
- ✅ Search box functionality
- ✅ Header elements visibility
- ✅ Products display
- ✅ Cart and wishlist navigation
- ✅ Footer elements

### Search Tests (`test_search.py`)
- ✅ Search from homepage
- ✅ Search results display
- ✅ Product titles and prices
- ✅ Click product from results
- ✅ No results handling
- ✅ Filter sidebar
- ✅ Pagination

### Navigation Tests (`test_navigation.py`)
- ✅ Page navigation
- ✅ Back/forward buttons
- ✅ Logo navigation
- ✅ Cart navigation
- ✅ Scroll functionality
- ✅ Page refresh

### Product Page Tests (`test_product_page.py`)
- ✅ Product page loads
- ✅ Product information display
- ✅ Price and images
- ✅ Add to cart button
- ✅ Quantity controls
- ✅ Product ratings
- ✅ Seller information

## 📸 Screenshots

Screenshots are automatically saved in the `screenshots/` directory:
- **On test failure**: Automatically captures screenshot
- **Manual capture**: Use `page.take_screenshot("name")`

## 📊 Reports

HTML reports are generated in the `reports/` directory with:
- Test results summary
- Pass/fail status
- Execution time
- Error details
- Screenshots (on failure)

## 🔧 Troubleshooting

### ChromeDriver issues
The framework uses `webdriver-manager` which automatically handles driver downloads. No manual setup needed!

### Element not found errors
- Increase wait timeouts in `utils/config.py`
- Use explicit waits: `wait_utils.wait_for_element_visible(locator)`

### Tests failing intermittently
- Add page load wait: `page.wait_for_page_load()`
- Increase `EXPLICIT_WAIT` in config

### Browser not opening
- Verify browser is installed
- Try different browser in `config.py`

## 🎯 Best Practices

1. **Use Page Objects**: Never interact with elements directly in tests
2. **Use Explicit Waits**: Avoid `time.sleep()`, use wait utilities
3. **Keep Tests Independent**: Each test should run standalone
4. **Use Meaningful Names**: Test names should describe what they test
5. **Add Assertions**: Every test should have assertions
6. **Handle Failures**: Take screenshots on failure for debugging

## 📚 Additional Resources

- [Selenium Documentation](https://selenium-python.readthedocs.io/)
- [Pytest Documentation](https://docs.pytest.org/)
- [Page Object Model](https://selenium-python.readthedocs.io/page-objects.html)

## 🤝 Contributing

1. Add new page objects in `pages/`
2. Add new tests in `tests/`
3. Update `README.md` with new features
4. Follow existing code structure

## 📄 License

This project is for educational and testing purposes.

---

**Happy Testing! 🚀**
