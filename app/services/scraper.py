"""
Google Maps Scraper Service

Scrapes business information from Google Maps without using paid APIs.
Uses Selenium for browser automation.
"""
import random
import time
import re
from typing import Optional
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException
from webdriver_manager.chrome import ChromeDriverManager

from config.settings import SCRAPING, USER_AGENTS, LEAD_CRITERIA
from config.countries import get_category_for_day


class GoogleMapsScraper:
    """Scraper for Google Maps business listings."""

    def __init__(self):
        self.driver = None
        self.wait = None

    def _get_random_user_agent(self) -> str:
        """Get a random user agent."""
        return random.choice(USER_AGENTS)

    def _random_delay(self):
        """Add a random delay to avoid detection."""
        delay = random.uniform(SCRAPING["delay_min"], SCRAPING["delay_max"])
        time.sleep(delay)

    def start_browser(self):
        """Initialize the Selenium browser."""
        options = Options()

        if SCRAPING["headless"]:
            options.add_argument("--headless=new")

        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
        options.add_argument("--disable-gpu")
        options.add_argument("--window-size=1920,1080")
        options.add_argument(f"--user-agent={self._get_random_user_agent()}")
        options.add_argument("--disable-blink-features=AutomationControlled")
        options.add_experimental_option("excludeSwitches", ["enable-automation"])
        options.add_experimental_option("useAutomationExtension", False)

        service = Service(ChromeDriverManager().install())
        self.driver = webdriver.Chrome(service=service, options=options)
        self.driver.execute_script(
            "Object.defineProperty(navigator, 'webdriver', {get: () => undefined})"
        )
        self.wait = WebDriverWait(self.driver, SCRAPING["timeout"])

    def stop_browser(self):
        """Close the browser."""
        if self.driver:
            self.driver.quit()
            self.driver = None

    def search_businesses(
        self, query: str, country: str, city: str
    ) -> list[dict]:
        """
        Search for businesses on Google Maps.

        Args:
            query: Search query (e.g., "restaurant")
            country: Target country
            city: Target city

        Returns:
            List of business dictionaries
        """
        if not self.driver:
            self.start_browser()

        businesses = []
        search_term = f"{query} in {city}, {country}"

        try:
            # Navigate to Google Maps
            self.driver.get("https://www.google.com/maps")
            self._random_delay()

            # Accept cookies if prompted (for EU regions)
            try:
                accept_btn = self.driver.find_element(
                    By.XPATH, "//button[contains(., 'Accept')]"
                )
                accept_btn.click()
                self._random_delay()
            except NoSuchElementException:
                pass

            # Find and use the search box
            search_box = self.wait.until(
                EC.presence_of_element_located((By.ID, "searchboxinput"))
            )
            search_box.clear()
            search_box.send_keys(search_term)
            search_box.send_keys(Keys.ENTER)

            self._random_delay()
            time.sleep(3)  # Wait for results to load

            # Scroll to load more results
            self._scroll_results()

            # Extract business listings
            businesses = self._extract_listings(country, city)

        except TimeoutException:
            print(f"Timeout while searching for '{search_term}'")
        except Exception as e:
            print(f"Error during search: {e}")

        return businesses

    def _scroll_results(self, scroll_count: int = 3):
        """Scroll through results to load more."""
        try:
            # Find the scrollable results panel
            results_panel = self.driver.find_element(
                By.CSS_SELECTOR, 'div[role="feed"]'
            )

            for _ in range(scroll_count):
                self.driver.execute_script(
                    "arguments[0].scrollTop = arguments[0].scrollHeight", results_panel
                )
                time.sleep(2)
        except NoSuchElementException:
            pass

    def _extract_listings(self, country: str, city: str) -> list[dict]:
        """Extract business information from search results."""
        businesses = []

        try:
            # Find all business listings
            listings = self.driver.find_elements(By.CSS_SELECTOR, 'div[role="feed"] > div > div > a')

            for i, listing in enumerate(listings[: SCRAPING["max_results_per_search"]]):
                try:
                    business = self._extract_business_details(listing, country, city)
                    if business and self._meets_criteria(business):
                        businesses.append(business)
                        self._random_delay()
                except Exception as e:
                    print(f"Error extracting listing {i}: {e}")
                    continue

        except NoSuchElementException:
            print("No listings found")

        return businesses

    def _extract_business_details(
        self, listing_element, country: str, city: str
    ) -> Optional[dict]:
        """Extract details from a single business listing."""
        try:
            # Click on the listing to get full details
            listing_element.click()
            time.sleep(2)

            business = {
                "country": country,
                "city": city,
            }

            # Extract business name
            try:
                name_elem = self.wait.until(
                    EC.presence_of_element_located((By.CSS_SELECTOR, "h1.DUwDvf"))
                )
                business["business_name"] = name_elem.text
            except (TimeoutException, NoSuchElementException):
                return None

            # Extract place ID from URL
            current_url = self.driver.current_url
            place_id_match = re.search(r"!1s([^!]+)", current_url)
            if place_id_match:
                business["place_id"] = place_id_match.group(1)
            business["google_maps_url"] = current_url

            # Extract rating
            try:
                rating_elem = self.driver.find_element(By.CSS_SELECTOR, "div.F7nice span[aria-hidden='true']")
                rating_text = rating_elem.text
                business["google_rating"] = float(rating_text.replace(",", "."))
            except (NoSuchElementException, ValueError):
                business["google_rating"] = None

            # Extract review count
            try:
                reviews_elem = self.driver.find_element(
                    By.CSS_SELECTOR, "div.F7nice span[aria-label*='review']"
                )
                reviews_text = reviews_elem.get_attribute("aria-label")
                reviews_match = re.search(r"([\d,]+)", reviews_text)
                if reviews_match:
                    business["review_count"] = int(reviews_match.group(1).replace(",", ""))
            except (NoSuchElementException, ValueError):
                business["review_count"] = 0

            # Extract category
            try:
                category_elem = self.driver.find_element(
                    By.CSS_SELECTOR, "button.DkEaL"
                )
                business["business_category"] = category_elem.text
            except NoSuchElementException:
                business["business_category"] = None

            # Extract address
            try:
                address_elem = self.driver.find_element(
                    By.CSS_SELECTOR, 'button[data-item-id="address"]'
                )
                business["address"] = address_elem.text
            except NoSuchElementException:
                business["address"] = None

            # Extract phone number
            try:
                phone_elem = self.driver.find_element(
                    By.CSS_SELECTOR, 'button[data-item-id^="phone:"]'
                )
                business["phone"] = phone_elem.text
            except NoSuchElementException:
                business["phone"] = None

            # Extract website
            try:
                website_elem = self.driver.find_element(
                    By.CSS_SELECTOR, 'a[data-item-id="authority"]'
                )
                business["website_url"] = website_elem.get_attribute("href")
            except NoSuchElementException:
                business["website_url"] = None

            return business

        except Exception as e:
            print(f"Error extracting business details: {e}")
            return None

    def _meets_criteria(self, business: dict) -> bool:
        """Check if business meets the lead criteria."""
        # Check rating
        if business.get("google_rating"):
            if business["google_rating"] < LEAD_CRITERIA["min_rating"]:
                return False
        else:
            # No rating available, skip
            return False

        # Check reviews (if minimum is set)
        if LEAD_CRITERIA["min_reviews"] > 0:
            if business.get("review_count", 0) < LEAD_CRITERIA["min_reviews"]:
                return False

        # Must have contact info
        if not business.get("phone") and not business.get("website_url"):
            return False

        return True

    def find_leads_for_country(
        self, country: str, city: str = None, category: str = None, day_number: int = 0
    ) -> list[dict]:
        """
        Find leads for a specific country.

        Args:
            country: Target country
            city: Specific city (optional, random if not provided)
            category: Business category (optional, uses rotation if not provided)
            day_number: Day number for category rotation

        Returns:
            List of business leads
        """
        from config.countries import get_random_city, get_cities_for_country

        if not city:
            city = get_random_city(country)

        if not category:
            category = get_category_for_day(day_number)

        print(f"Searching for '{category}' in {city}, {country}...")

        leads = self.search_businesses(category, country, city)

        print(f"Found {len(leads)} potential leads")
        return leads


def run_daily_scrape(countries: list[str] = None) -> dict:
    """
    Run the daily lead generation scrape.

    Args:
        countries: List of countries to scrape (all if None)

    Returns:
        Dictionary with results per country
    """
    from datetime import datetime
    from config.countries import get_country_list

    if countries is None:
        countries = get_country_list()

    day_number = datetime.now().timetuple().tm_yday  # Day of year for rotation

    scraper = GoogleMapsScraper()
    results = {}

    try:
        scraper.start_browser()

        for country in countries:
            print(f"\n{'='*50}")
            print(f"Processing: {country}")
            print(f"{'='*50}")

            leads = scraper.find_leads_for_country(country, day_number=day_number)
            results[country] = leads

            # Add delay between countries
            scraper._random_delay()

    finally:
        scraper.stop_browser()

    return results
