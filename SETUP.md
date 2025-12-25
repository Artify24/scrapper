# Quick Setup Guide

## 📦 Installation

### Step 1: Install Dependencies
```bash
cd online/new
pip install -r requirements.txt
```

### Step 2: Verify Installation
```bash
python -c "from scraper import AdvancedBusinessScraper; print('✅ Installation successful!')"
```

## 🚀 Quick Start

### Option 1: Command Line (Easiest)
```bash
# Basic usage
python -m main https://calendly.com

# With headless mode
python -m main https://notion.so --headless

# With custom output directory
python -m main https://github.com --output-dir ./results --max-pages 15
```

### Option 2: Python Script
```python
from scraper import AdvancedBusinessScraper

with AdvancedBusinessScraper(headless=True) as scraper:
    data = scraper.scrape_website("https://calendly.com", max_pages=8)
    print(scraper.get_analysis_report(data))
```

### Option 3: Import as Library
```python
from new import AdvancedBusinessScraper

scraper = AdvancedBusinessScraper()
try:
    business_data = scraper.scrape_website("https://example.com")
    # Process data...
finally:
    scraper.close()
```

## 📁 File Structure
```
new/
├── __init__.py              # Package entry point
├── config.py                # All settings and constants
├── models.py                # Data structures
├── utils.py                 # Helper functions
├── extractors.py            # Data extraction classes
├── scraper.py               # Main scraper class
├── main.py                  # CLI interface
├── example.py               # Usage examples
├── requirements.txt         # Dependencies
├── README.md               # Full documentation
└── SETUP.md                # This file
```

## ⚙️ Configuration

Edit `config.py` to customize:

```python
# Example customizations
MAX_PAGES_TO_SCRAPE = 15          # Scrape more pages
MAX_PRICING_CARDS = 15             # Extract more pricing
WAIT_TIMEOUT = 20                  # Increase timeout
```

## 🔧 Troubleshooting

### Issue: "ChromeDriver not found"
**Solution:** The script auto-downloads the correct version. Make sure you have internet access.

### Issue: "Element not found" errors
**Solution:** These are normal and handled gracefully. The scraper continues with available data.

### Issue: Website blocks scraper
**Solution:** Try `--headless` mode or add delays in `config.py`:
```python
SCROLL_DELAY = 1.0  # Increase from 0.5
BUTTON_CLICK_DELAY = 0.5  # Increase from 0.2
```

### Issue: Slow scraping on slow websites
**Solution:** Increase timeout:
```python
scraper = AdvancedBusinessScraper(wait_timeout=30)
```

## 📊 Output Files

The scraper generates:
- **business_data.json** - Complete raw data in JSON format
- **business_intelligence_report.txt** - Formatted summary report

## 🎯 Common Use Cases

### 1. Analyze a single website
```bash
python -m main https://notion.so --headless
```

### 2. Research competitors
```python
for url in ["https://competitor1.com", "https://competitor2.com"]:
    data = scraper.scrape_website(url, max_pages=5)
    print(scraper.get_analysis_report(data))
```

### 3. Build a database
```python
websites = [...]  # List of URLs
for url in websites:
    data = scraper.scrape_website(url)
    # Save to database
```

## 📚 Next Steps

1. Read [README.md](README.md) for comprehensive documentation
2. Check [example.py](example.py) for detailed usage patterns
3. Review [config.py](config.py) to customize behavior
4. Explore data structures in [models.py](models.py)

## ✅ Verification Checklist

- [ ] Dependencies installed (`pip list | grep selenium`)
- [ ] Can import module (`python -c "from new import AdvancedBusinessScraper"`)
- [ ] Command line works (`python -m main https://example.com`)
- [ ] Output files generated (check for .json and .txt files)

## 🆘 Getting Help

1. Check error messages - they're descriptive
2. Enable logging - check console output
3. Try with `--headless` mode
4. Check website structure - some sites may need custom extractors
5. Review `example.py` for similar use cases

## 🚀 You're Ready!

Start scraping business intelligence now:
```bash
python -m main https://calendly.com
```

Happy scraping! 🎉
