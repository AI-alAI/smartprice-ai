from abc import ABC, abstractmethod
from typing import List, Optional, Dict, Any
from dataclasses import dataclass
from playwright.async_api import async_playwright, Browser, Page
import asyncio
from app.core.config import settings


@dataclass
class ScrapedProduct:
    """Normalized product data from scraping."""
    title: str
    brand: Optional[str]
    category: Optional[str]
    image: Optional[str]
    description: Optional[str]
    current_price: float
    currency: str
    rating: float
    product_url: str
    store: str


class BaseScraper(ABC):
    """Abstract base class for all scrapers."""
    
    def __init__(self):
        self.store_name: str = ""
        self.base_url: str = ""
        self.user_agent = settings.SCRAPER_USER_AGENT
        self.timeout = settings.SCRAPER_TIMEOUT
    
    @abstractmethod
    async def search_products(self, query: str, max_results: int = 20) -> List[ScrapedProduct]:
        """Search for products and return scraped data."""
        pass
    
    @abstractmethod
    async def get_product_details(self, product_url: str) -> Optional[ScrapedProduct]:
        """Get detailed information for a specific product."""
        pass
    
    async def _create_browser_context(self) -> tuple[Browser, Page]:
        """Create a browser context with proper settings."""
        playwright = await async_playwright().start()
        browser = await playwright.chromium.launch(headless=True)
        context = await browser.new_context(
            user_agent=self.user_agent,
            viewport={'width': 1920, 'height': 1080}
        )
        page = await context.new_page()
        page.set_default_timeout(self.timeout * 1000)
        return browser, page
    
    async def _safe_goto(self, page: Page, url: str) -> bool:
        """Safely navigate to a URL with error handling."""
        try:
            await page.goto(url, wait_until='domcontentloaded', timeout=self.timeout * 1000)
            return True
        except Exception as e:
            print(f"Error navigating to {url}: {e}")
            return False
    
    async def _extract_text(self, page: Page, selector: str) -> Optional[str]:
        """Extract text from a page element safely."""
        try:
            element = await page.query_selector(selector)
            if element:
                return await element.inner_text()
        except Exception:
            pass
        return None
    
    async def _extract_attribute(self, page: Page, selector: str, attribute: str) -> Optional[str]:
        """Extract an attribute from a page element safely."""
        try:
            element = await page.query_selector(selector)
            if element:
                return await element.get_attribute(attribute)
        except Exception:
            pass
        return None
    
    def _clean_price(self, price_text: str) -> float:
        """Clean and convert price text to float."""
        if not price_text:
            return 0.0
        
        # Remove currency symbols and whitespace
        cleaned = price_text.replace('$', '').replace('€', '').replace('£', '').replace(',', '').strip()
        
        try:
            return float(cleaned)
        except ValueError:
            return 0.0
    
    def _clean_rating(self, rating_text: str) -> float:
        """Clean and convert rating text to float."""
        if not rating_text:
            return 0.0
        
        try:
            # Extract number from text like "4.5 out of 5" or "4.5"
            import re
            match = re.search(r'[\d.]+', rating_text)
            if match:
                return float(match.group())
        except Exception:
            pass
        return 0.0
