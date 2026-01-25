"""
Application settings and configuration.
Update the placeholder values with your actual information.
"""
import os
from pathlib import Path

# Base directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Database
DATABASE_PATH = BASE_DIR / "data" / "leads.db"
SQLALCHEMY_DATABASE_URI = f"sqlite:///{DATABASE_PATH}"

# Flask settings
SECRET_KEY = os.environ.get("SECRET_KEY", "change-this-secret-key-in-production")
DEBUG = os.environ.get("DEBUG", "True").lower() == "true"

# Company Information (UPDATE THESE PLACEHOLDERS)
COMPANY_INFO = {
    "name": "Helixya",
    "email": "contact@helixya.com",  # PLACEHOLDER - Update with actual email
    "phone": "+1-XXX-XXX-XXXX",  # PLACEHOLDER - Update with actual phone
    "whatsapp": "+1-XXX-XXX-XXXX",  # PLACEHOLDER - Update with actual WhatsApp
    "website": "https://helixya.com",  # PLACEHOLDER - Update with actual website
    "sender_name": "Team Helixya",  # PLACEHOLDER - Update with sender name
}

# Lead Criteria
LEAD_CRITERIA = {
    "min_rating": 3.0,  # Minimum Google rating (above 3)
    "min_reviews": 0,  # No minimum reviews required
    "leads_per_country": 1,  # 1 lead per country per day
}

# Package Pricing (UPDATE WHEN READY)
PACKAGES = {
    "landing_page": {
        "name": "Single-Page Landing Page",
        "description": "One-page modern website with contact form",
        "features": [
            "Mobile responsive design",
            "Contact form",
            "Basic SEO optimization",
            "Fast loading speed",
        ],
        "price": "Contact for pricing",  # Update with actual price
    },
    "five_page_website": {
        "name": "5-Page Website Package",
        "description": "Complete business website",
        "features": [
            "Homepage",
            "About Page",
            "Services Page",
            "Contact Page",
            "Additional page of your choice",
            "Mobile responsive",
            "Basic SEO",
        ],
        "price": "Contact for pricing",  # Update with actual price
    },
    "business_application": {
        "name": "Business Application",
        "description": "Custom web/mobile application",
        "features": [
            "Custom development",
            "Based on your requirements",
            "Scalable architecture",
            "Ongoing support",
        ],
        "price": "Contact for pricing",
    },
    "social_media": {
        "name": "Social Media Package",
        "description": "Complete social media management",
        "features": [
            "Social media setup/optimization",
            "Content calendar",
            "Regular posting",
            "Engagement management",
        ],
        "price": "Contact for pricing",  # Update with actual price
    },
}

# Default admin credentials (CHANGE AFTER FIRST LOGIN)
DEFAULT_ADMIN = {
    "username": "admin",
    "password": "admin",  # Change this immediately after first login
}

# Scraping settings
SCRAPING = {
    "delay_min": 2,  # Minimum delay between requests (seconds)
    "delay_max": 5,  # Maximum delay between requests (seconds)
    "max_results_per_search": 20,  # Max results to process per search
    "headless": True,  # Run browser in headless mode
    "timeout": 30,  # Page load timeout in seconds
}

# User agents for rotation
USER_AGENTS = [
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:121.0) Gecko/20100101 Firefox/121.0",
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.2 Safari/605.1.15",
]
