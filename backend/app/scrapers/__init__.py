from app.scrapers.base import BaseScraper, ScrapedProduct
from app.scrapers.amazon_scraper import AmazonScraper
from app.scrapers.jumia_scraper import JumiaScraper
from app.scrapers.scraper_factory import ScraperFactory

__all__ = [
    "BaseScraper",
    "ScrapedProduct",
    "AmazonScraper",
    "JumiaScraper",
    "ScraperFactory",
]
