"""
Website Analyzer Service

Analyzes websites to determine their quality and status.
"""
import requests
from urllib.parse import urlparse
from typing import Optional
import validators


class WebsiteAnalyzer:
    """Analyzer for checking website status and quality."""

    # Quality indicators (lower is worse)
    QUALITY_SCORES = {
        "no_ssl": -30,
        "slow_load": -20,
        "redirect_to_social": -25,
        "parking_page": -40,
        "under_construction": -35,
        "basic_template": -15,
        "no_mobile_viewport": -20,
        "very_small_page": -25,
    }

    # Keywords indicating low quality or no real website
    PARKING_KEYWORDS = [
        "domain for sale",
        "buy this domain",
        "parked domain",
        "this domain is parked",
        "coming soon",
        "under construction",
        "website coming soon",
        "site under construction",
        "page not found",
        "404 error",
    ]

    SOCIAL_DOMAINS = [
        "facebook.com",
        "instagram.com",
        "twitter.com",
        "linkedin.com",
        "youtube.com",
        "tiktok.com",
    ]

    def __init__(self, timeout: int = 10):
        self.timeout = timeout
        self.session = requests.Session()
        self.session.headers.update(
            {
                "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
            }
        )

    def analyze(self, url: str) -> dict:
        """
        Analyze a website and return status and quality information.

        Args:
            url: The website URL to analyze

        Returns:
            Dictionary with status, quality_score, and details
        """
        result = {
            "url": url,
            "status": "none",  # none, broken, low_quality, good
            "quality_score": 100,
            "issues": [],
            "details": {},
        }

        if not url:
            result["status"] = "none"
            result["issues"].append("No website URL provided")
            return result

        # Validate URL format
        if not self._is_valid_url(url):
            result["status"] = "broken"
            result["issues"].append("Invalid URL format")
            return result

        # Check if it's just a social media link
        if self._is_social_media(url):
            result["status"] = "low_quality"
            result["quality_score"] += self.QUALITY_SCORES["redirect_to_social"]
            result["issues"].append("URL is a social media page, not a business website")
            return result

        # Try to fetch the website
        try:
            response = self.session.get(url, timeout=self.timeout, allow_redirects=True)
            result["details"]["status_code"] = response.status_code
            result["details"]["final_url"] = response.url
            result["details"]["load_time"] = response.elapsed.total_seconds()

            # Check HTTP status
            if response.status_code == 404:
                result["status"] = "broken"
                result["issues"].append("Website returns 404 Not Found")
                return result
            elif response.status_code >= 400:
                result["status"] = "broken"
                result["issues"].append(f"Website returns error: {response.status_code}")
                return result

            # Check if redirected to social media
            if self._is_social_media(response.url):
                result["status"] = "low_quality"
                result["quality_score"] += self.QUALITY_SCORES["redirect_to_social"]
                result["issues"].append("Website redirects to social media")
                return result

            # Analyze content
            content = response.text.lower()
            content_length = len(response.text)

            # Check SSL
            if not response.url.startswith("https"):
                result["quality_score"] += self.QUALITY_SCORES["no_ssl"]
                result["issues"].append("No SSL certificate (not HTTPS)")

            # Check load time
            if response.elapsed.total_seconds() > 5:
                result["quality_score"] += self.QUALITY_SCORES["slow_load"]
                result["issues"].append("Slow loading time (>5 seconds)")

            # Check for parking page indicators
            for keyword in self.PARKING_KEYWORDS:
                if keyword in content:
                    result["quality_score"] += self.QUALITY_SCORES["parking_page"]
                    result["issues"].append(f"Appears to be a parked/placeholder page")
                    result["status"] = "low_quality"
                    break

            # Check page size (very small pages are suspicious)
            if content_length < 1000:
                result["quality_score"] += self.QUALITY_SCORES["very_small_page"]
                result["issues"].append("Very small page content")

            # Check for mobile viewport
            if 'viewport' not in content:
                result["quality_score"] += self.QUALITY_SCORES["no_mobile_viewport"]
                result["issues"].append("No mobile viewport meta tag")

            # Determine final status based on quality score
            if result["quality_score"] >= 70:
                result["status"] = "good"
            elif result["quality_score"] >= 40:
                result["status"] = "low_quality"
            else:
                result["status"] = "low_quality"

        except requests.exceptions.SSLError:
            result["status"] = "broken"
            result["issues"].append("SSL certificate error")
        except requests.exceptions.ConnectionError:
            result["status"] = "broken"
            result["issues"].append("Could not connect to website")
        except requests.exceptions.Timeout:
            result["status"] = "broken"
            result["issues"].append("Website timed out")
        except requests.exceptions.TooManyRedirects:
            result["status"] = "broken"
            result["issues"].append("Too many redirects")
        except Exception as e:
            result["status"] = "broken"
            result["issues"].append(f"Error: {str(e)}")

        return result

    def _is_valid_url(self, url: str) -> bool:
        """Check if URL is valid."""
        if not url:
            return False

        # Add protocol if missing
        if not url.startswith(("http://", "https://")):
            url = "https://" + url

        return validators.url(url) is True

    def _is_social_media(self, url: str) -> bool:
        """Check if URL is a social media link."""
        if not url:
            return False

        parsed = urlparse(url)
        domain = parsed.netloc.lower()

        for social in self.SOCIAL_DOMAINS:
            if social in domain:
                return True

        return False

    def get_website_status(self, url: str) -> str:
        """
        Quick check to get just the website status.

        Returns: none, broken, low_quality, or good
        """
        result = self.analyze(url)
        return result["status"]

    def is_target_lead(self, url: str) -> bool:
        """
        Check if this business is a good lead target
        (no website or low quality website).
        """
        if not url:
            return True  # No website = good target

        status = self.get_website_status(url)
        return status in ["none", "broken", "low_quality"]


def analyze_lead_website(url: str) -> dict:
    """Convenience function to analyze a lead's website."""
    analyzer = WebsiteAnalyzer()
    return analyzer.analyze(url)
