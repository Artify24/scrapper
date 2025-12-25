"""
Production-ready web scraper for business analysis
Entry point and usage examples
"""

import json
import argparse
from pathlib import Path
from scraper import AdvancedBusinessScraper
from utils import setup_logger


logger = setup_logger(__name__)


def scrape_business(url: str, max_pages: int = 20, headless: bool = False, output_dir: str = ".") -> dict:
    """
    Scrape business website and return intelligence data
    
    Args:
        url: Website URL to scrape
        max_pages: Maximum pages to scrape (default: 10)
        headless: Run browser in headless mode (default: False)
        output_dir: Directory to save output files (default: current directory)
    
    Returns:
        Dictionary of business intelligence data
    """
    output_path = Path(output_dir)
    output_path.mkdir(parents=True, exist_ok=True)
    
    scraper = AdvancedBusinessScraper(headless=headless)
    
    try:
        # Scrape website
        business_data = scraper.scrape_website(url, max_pages=max_pages)
        
        # Generate report
        report = scraper.get_analysis_report(business_data)
        print(report)
        
        # Save report
        report_file = output_path / "business_intelligence_report.txt"
        with open(report_file, "w", encoding="utf-8") as f:
            f.write(report)
        logger.info(f"📄 Report saved to: {report_file}")
        
        # Save raw data
        data_file = output_path / "business_data.json"
        with open(data_file, "w", encoding="utf-8") as f:
            json.dump(business_data.to_dict(), f, indent=2, default=str)
        logger.info(f"💾 Data saved to: {data_file}")
        
        return business_data.to_dict()
    
    finally:
        scraper.close()


def main():
    """Command-line interface"""
    parser = argparse.ArgumentParser(
        description="Advanced Web Scraper for Business Intelligence",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python -m new https://calendly.com
  python -m new https://notion.so --max-pages 15 --headless
  python -m new https://github.com --output-dir ./results --headless
        """
    )
    
    parser.add_argument(
        "url",
        help="Website URL to scrape (e.g., https://example.com)"
    )
    
    parser.add_argument(
        "--max-pages",
        type=int,
        default=10,
        help="Maximum number of pages to scrape (default: 10)"
    )
    
    parser.add_argument(
        "--headless",
        action="store_true",
        help="Run browser in headless mode (default: False)"
    )
    
    parser.add_argument(
        "--output-dir",
        type=str,
        default=".",
        help="Directory to save output files (default: current directory)"
    )
    
    args = parser.parse_args()
    
    # Validate URL
    if not args.url.startswith(("http://", "https://")):
        args.url = "https://" + args.url
    
    logger.info(f"Starting scrape for: {args.url}")
    logger.info(f"Max pages: {args.max_pages}")
    logger.info(f"Headless mode: {args.headless}")
    logger.info(f"Output directory: {args.output_dir}")
    
    try:
        scrape_business(
            url=args.url,
            max_pages=args.max_pages,
            headless=args.headless,
            output_dir=args.output_dir
        )
        logger.info("✅ Scraping completed successfully!")
    
    except Exception as e:
        logger.error(f"❌ Scraping failed: {e}")
        raise


if __name__ == "__main__":
    main()
