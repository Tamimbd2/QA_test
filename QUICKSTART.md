# 🚀 Quick Start Guide - Daraz Selenium Test Framework

## ⚡ Getting Started (5 minutes)

### 1. Install Dependencies
```bash
cd daraz_selenium_project
python -m pip install -r requirements.txt
```

### 2. Run Your First Test
```bash
# Run a single test to verify setup
pytest tests/test_homepage.py::TestHomepage::test_homepage_loads_successfully -v
```

### 3. Run All Tests
```bash
# Run all tests with output
pytest tests/ -v -s
```

## 🎯 Common Commands

### Run Specific Test Files
```bash
# Homepage tests only
pytest tests/test_homepage.py -v

# Search tests only
pytest tests/test_search.py -v

# Navigation tests only
pytest tests/test_navigation.py -v

# Product page tests only
pytest tests/test_product_page.py -v
```

### Run with HTML Report
```bash
pytest tests/ --html=reports/test_report.html --self-contained-html
```

### Run Tests in Parallel (Faster)
```bash
pytest tests/ -n auto
```

### Run in Headless Mode
Edit `utils/config.py` and set:
```python
HEADLESS = True
```
Then run tests normally.

## 📊 View Results

### Console Output
- ✅ Green = Passed
- ❌ Red = Failed  
- ⊘ Yellow = Skipped

### HTML Report
Open `reports/test_report.html` in your browser after running tests with `--html` flag

### Screenshots
- Location: `screenshots/` folder
- Automatic on test failure
- Manual: Use `page.take_screenshot("name")`

## 🔧 Configuration

Edit `utils/config.py` to customize:

```python
BROWSER = "chrome"          # chrome, firefox, edge
HEADLESS = False           # True for headless mode
TEST_SEARCH_QUERY = "laptop"  # Default search term
IMPLICIT_WAIT = 10         # Wait time in seconds
```

## 💡 Example: Writing a New Test

Create `tests/test_my_feature.py`:

```python
from pages.homepage_page import HomepagePage

class TestMyFeature:
    def test_my_scenario(self, driver):
        """Test description"""
        # Navigate to homepage
        homepage = HomepagePage(driver)
        homepage.load()
        
        # Perform actions
        homepage.search_product("laptop")
        
        # Add assertions
        assert homepage.is_loaded(), "Homepage not loaded"
```

Run it:
```bash
pytest tests/test_my_feature.py -v
```

## 🆘 Troubleshooting

### Browser doesn't open
- Make sure Chrome is installed
- Try: `BROWSER = "edge"` in config.py

### Tests are slow
- Use headless mode: `HEADLESS = True`
- Run in parallel: `pytest tests/ -n auto`

### Elements not found
- Increase wait time in `config.py`
- Check if Daraz website structure changed

### Import errors
- Make sure you're in `daraz_selenium_project` directory
- Reinstall: `python -m pip install -r requirements.txt`

## 📚 Next Steps

1. ✅ Run all tests: `pytest tests/ -v`
2. ✅ Check screenshots folder for any failures
3. ✅ Generate HTML report
4. ✅ Modify `utils/config.py` for your needs
5. ✅ Write your own test cases

## 🎓 Learning Resources

- **Page Objects**: See `pages/` folder for examples
- **Test Examples**: See `tests/` folder
- **Utilities**: See `utils/` folder
- **Full Documentation**: See `README.md`

---

**Ready to test! 🚀**

**Run this command to start:**
```bash
pytest tests/test_homepage.py -v -s
```
