from typing import List, Optional
from app.scrapers.base import BaseScraper, ScrapedProduct


class AmazonScraper(BaseScraper):
    """Amazon product scraper."""
    
    def __init__(self):
        super().__init__()
        self.store_name = "Amazon"
        self.base_url = "https://www.amazon.com"
    
    async def search_products(self, query: str, max_results: int = 20) -> List[ScrapedProduct]:
        """Search for products on Amazon."""
        products = []
        browser = None
        
        try:
            browser, page = await self._create_browser_context()
            
            search_url = f"{self.base_url}/s?k={query.replace(' ', '+')}"
            if not await self._safe_goto(page, search_url):
                return products
            
            # Wait for search results to load
            await page.wait_for_selector('[data-component-type="s-search-result"]', timeout=10000)
            
            # Extract product cards
            product_cards = await page.query_selector_all('[data-component-type="s-search-result"]')
            
            for card in product_cards[:max_results]:
                try:
                    product = await self._extract_product_from_card(page, card)
                    if product:
                        products.append(product)
                except Exception as e:
                    print(f"Error extracting product from card: {e}")
                    continue
            
        except Exception as e:
            print(f"Error searching Amazon: {e}")
        finally:
            if browser:
                await browser.close()
        
        return products
    
    async def _extract_product_from_card(self, page, card) -> Optional[ScrapedProduct]:
        """Extract product data from a search result card."""
        try:
            # Title
            title_elem = await card.query_selector('h2 a span')
            title = await title_elem.inner_text() if title_elem else ""
            
            if not title:
                return None
            
            # Product URL
            url_elem = await card.query_selector('h2 a')
            product_url = await url_elem.get_attribute('href') if url_elem else ""
            if product_url and not product_url.startswith('http'):
                product_url = f"{self.base_url}{product_url}"
            
            # Price
            price_elem = await card.query_selector('.a-price .a-offscreen')
            price_text = await price_elem.inner_text() if price_elem else "0"
            current_price = self._clean_price(price_text)
            
            # Image
            image_elem = await card.query_selector('.s-image')
            image = await image_elem.get_attribute('src') if image_elem else ""
            
            # Rating
            rating_elem = await card.query_selector('i.a-icon-star-small')
            rating_text = await rating_elem.get_attribute('aria-label') if rating_elem else ""
            rating = self._clean_rating(rating_text)
            
            # Brand (try to extract from title or brand element)
            brand_elem = await card.query_selector('.a-size-base.a-color-secondary')
            brand = await brand_elem.inner_text() if brand_elem else None
            
            return ScrapedProduct(
                title=title,
                brand=brand,
                category=None,
                image=image,
                description=None,
                current_price=current_price,
                currency="USD",
                rating=rating,
                product_url=product_url,
                store=self.store_name
            )
        except Exception as e:
            print(f"Error extracting product card: {e}")
            return None
    
    async def get_product_details(self, product_url: str) -> Optional[ScrapedProduct]:
        """Get detailed information for a specific Amazon product."""
        browser = None
        
        try:
            browser, page = await self._create_browser_context()
            
            if not await self._safe_goto(page, product_url):
                return None
            
            # Wait for product details to load
            await page.wait_for_selector('#productTitle', timeout=10000)
            
            # Title
            title = await self._extract_text(page, '#productTitle')
            
            # Price
            price_text = await self._extract_text(page, '.a-price .a-offscreen')
            current_price = self._clean_price(price_text)
            
            # Image
            image = await self._extract_attribute(page, '#landingImage', 'src')
            
            # Rating
            rating_text = await self._extract_attribute(page, 'i.a-icon-star-large', 'aria-label')
            rating = self._clean_rating(rating_text)
            
            # Description
            description = await self._extract_text(page, '#productDescription')
            
            # Brand
            brand = await self._extract_text(page, '#bylineInfo')
            if brand:
                brand = brand.replace('Brand: ', '').replace('Visit the ', '').replace(' Store', '').strip()
            
            # Category (from breadcrumbs)
            category = await self._extract_text(page, '#wayfinding-breadcrumbs_feature_div')
            
            return ScrapedProduct(
                title=title,
                brand=brand,
                category=category,
                image=image,
                description=description,
                current_price=current_price,
                currency="USD",
                rating=rating,
                product_url=product_url,
                store=self.store_name
            )
            
        except Exception as e:
            print(f"Error getting Amazon product details: {e}")
            return None
        finally:
            if browser:
                await browser.close()
