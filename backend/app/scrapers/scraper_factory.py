from typing import Dict, Type
from app.scrapers.base import BaseScraper
from app.scrapers.amazon_scraper import AmazonScraper
from app.scrapers.jumia_scraper import JumiaScraper


class ScraperFactory:
    """Factory for creating scraper instances."""
    
    _scrapers: Dict[str, Type[BaseScraper]] = {
        "amazon": AmazonScraper,
        "jumia": JumiaScraper,
    }
    
    @classmethod
    def create_scraper(cls, store_name: str) -> BaseScraper:
        """Create a scraper instance for the given store."""
        store_name_lower = store_name.lower()
        
        if store_name_lower not in cls._scrapers:
            raise ValueError(f"No scraper available for store: {store_name}")
        
        return cls._scrapers[store_name_lower]()
    
    @classmethod
    def register_scraper(cls, store_name: str, scraper_class: Type[BaseScraper]):
        """Register a new scraper for a store."""
        cls._scrapers[store_name.lower()] = scraper_class
    
    @classmethod
    def get_available_stores(cls) -> list[str]:
        """Get list of available store names."""
        return list(cls._scrapers.keys())
