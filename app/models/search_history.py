"""
Search history model for tracking what has been searched.
"""
from datetime import datetime
from app import db


class SearchHistory(db.Model):
    """Model for tracking search history to avoid duplicates."""

    __tablename__ = "search_history"

    id = db.Column(db.Integer, primary_key=True)

    # Search parameters
    country = db.Column(db.String(100), nullable=False)
    city = db.Column(db.String(100), nullable=False)
    category = db.Column(db.String(100), nullable=False)
    search_query = db.Column(db.String(500))

    # Results
    results_found = db.Column(db.Integer, default=0)
    leads_added = db.Column(db.Integer, default=0)

    # Timestamp
    searched_at = db.Column(db.DateTime, default=datetime.utcnow)

    def __repr__(self):
        return f"<SearchHistory {self.category} in {self.city}, {self.country}>"

    @classmethod
    def was_searched_recently(cls, country: str, city: str, category: str, days: int = 7) -> bool:
        """Check if this combination was searched in the last N days."""
        from datetime import timedelta

        cutoff = datetime.utcnow() - timedelta(days=days)
        return (
            cls.query.filter_by(country=country, city=city, category=category)
            .filter(cls.searched_at >= cutoff)
            .first()
            is not None
        )

    @classmethod
    def log_search(cls, country: str, city: str, category: str, query: str, results: int, leads: int):
        """Log a search."""
        history = cls(
            country=country,
            city=city,
            category=category,
            search_query=query,
            results_found=results,
            leads_added=leads,
        )
        db.session.add(history)
        db.session.commit()
        return history
