"""
Target countries and cities configuration.
"""

COUNTRIES = {
    "Sri Lanka": {
        "code": "LK",
        "cities": [
            "Colombo",
            "Kandy",
            "Galle",
            "Negombo",
            "Jaffna",
            "Batticaloa",
            "Trincomalee",
            "Matara",
            "Kurunegala",
            "Ratnapura",
        ],
    },
    "United States": {
        "code": "US",
        "cities": [
            "New York",
            "Los Angeles",
            "Chicago",
            "Houston",
            "Phoenix",
            "Philadelphia",
            "San Antonio",
            "San Diego",
            "Dallas",
            "Miami",
            "Atlanta",
            "Boston",
            "Seattle",
            "Denver",
            "Austin",
        ],
    },
    "United Kingdom": {
        "code": "GB",
        "cities": [
            "London",
            "Manchester",
            "Birmingham",
            "Leeds",
            "Glasgow",
            "Liverpool",
            "Bristol",
            "Sheffield",
            "Edinburgh",
            "Cardiff",
        ],
    },
    "Dubai": {
        "code": "AE",
        "cities": [
            "Dubai",
            "Abu Dhabi",
            "Sharjah",
            "Ajman",
            "Ras Al Khaimah",
        ],
    },
    "Australia": {
        "code": "AU",
        "cities": [
            "Sydney",
            "Melbourne",
            "Brisbane",
            "Perth",
            "Adelaide",
            "Gold Coast",
            "Canberra",
            "Newcastle",
            "Hobart",
            "Darwin",
        ],
    },
    "Canada": {
        "code": "CA",
        "cities": [
            "Toronto",
            "Vancouver",
            "Montreal",
            "Calgary",
            "Edmonton",
            "Ottawa",
            "Winnipeg",
            "Quebec City",
            "Hamilton",
            "Victoria",
        ],
    },
}

# Business categories to search (rotates daily)
BUSINESS_CATEGORIES = [
    "restaurant",
    "salon",
    "spa",
    "gym",
    "fitness center",
    "dental clinic",
    "medical clinic",
    "law firm",
    "accounting firm",
    "real estate agency",
    "auto repair shop",
    "car dealership",
    "bakery",
    "cafe",
    "clothing store",
    "jewelry store",
    "florist",
    "pet store",
    "veterinary clinic",
    "photography studio",
    "wedding planner",
    "catering service",
    "cleaning service",
    "landscaping",
    "plumber",
    "electrician",
    "construction company",
    "interior designer",
    "travel agency",
    "hotel",
    "bed and breakfast",
]


def get_country_list():
    """Return list of all target countries."""
    return list(COUNTRIES.keys())


def get_cities_for_country(country: str) -> list:
    """Return list of cities for a given country."""
    return COUNTRIES.get(country, {}).get("cities", [])


def get_random_city(country: str) -> str:
    """Return a random city from the given country."""
    import random
    cities = get_cities_for_country(country)
    return random.choice(cities) if cities else None


def get_category_for_day(day_number: int) -> str:
    """Return a business category based on day number (rotating)."""
    return BUSINESS_CATEGORIES[day_number % len(BUSINESS_CATEGORIES)]
