"""
Lead model for storing business lead information.
"""
from datetime import datetime
from app import db


class Lead(db.Model):
    """Model for storing lead information."""

    __tablename__ = "leads"

    id = db.Column(db.Integer, primary_key=True)

    # Business Information
    business_name = db.Column(db.String(255), nullable=False)
    business_category = db.Column(db.String(100))
    description = db.Column(db.Text)

    # Location
    address = db.Column(db.String(500))
    city = db.Column(db.String(100), nullable=False)
    country = db.Column(db.String(100), nullable=False)

    # Google Business Info
    google_rating = db.Column(db.Float)
    review_count = db.Column(db.Integer, default=0)
    google_maps_url = db.Column(db.String(500))
    place_id = db.Column(db.String(255), unique=True)

    # Contact Information
    phone = db.Column(db.String(50))
    email = db.Column(db.String(255))
    whatsapp = db.Column(db.String(50))

    # Website Information
    website_url = db.Column(db.String(500))
    website_status = db.Column(
        db.String(20), default="none"
    )  # none, broken, low_quality, good

    # Social Media
    facebook = db.Column(db.String(500))
    instagram = db.Column(db.String(500))
    linkedin = db.Column(db.String(500))
    twitter = db.Column(db.String(500))

    # Outreach Status
    outreach_status = db.Column(
        db.String(20), default="pending"
    )  # pending, contacted, responded, converted, rejected
    notes = db.Column(db.Text)

    # Timestamps
    date_found = db.Column(db.DateTime, default=datetime.utcnow)
    date_contacted = db.Column(db.DateTime)
    date_updated = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationships
    outreach_history = db.relationship(
        "OutreachHistory", backref="lead", lazy="dynamic", cascade="all, delete-orphan"
    )
    generated_content = db.relationship(
        "GeneratedContent", backref="lead", lazy="dynamic", cascade="all, delete-orphan"
    )

    def __repr__(self):
        return f"<Lead {self.business_name} ({self.city}, {self.country})>"

    def to_dict(self):
        """Convert lead to dictionary."""
        return {
            "id": self.id,
            "business_name": self.business_name,
            "business_category": self.business_category,
            "description": self.description,
            "address": self.address,
            "city": self.city,
            "country": self.country,
            "google_rating": self.google_rating,
            "review_count": self.review_count,
            "google_maps_url": self.google_maps_url,
            "phone": self.phone,
            "email": self.email,
            "whatsapp": self.whatsapp,
            "website_url": self.website_url,
            "website_status": self.website_status,
            "facebook": self.facebook,
            "instagram": self.instagram,
            "linkedin": self.linkedin,
            "twitter": self.twitter,
            "outreach_status": self.outreach_status,
            "notes": self.notes,
            "date_found": self.date_found.isoformat() if self.date_found else None,
            "date_contacted": self.date_contacted.isoformat() if self.date_contacted else None,
        }

    @classmethod
    def get_by_country(cls, country: str):
        """Get all leads for a specific country."""
        return cls.query.filter_by(country=country).order_by(cls.date_found.desc()).all()

    @classmethod
    def get_today_leads(cls):
        """Get leads found today."""
        today = datetime.utcnow().date()
        return cls.query.filter(
            db.func.date(cls.date_found) == today
        ).all()

    @classmethod
    def get_pending_leads(cls):
        """Get leads that haven't been contacted."""
        return cls.query.filter_by(outreach_status="pending").all()

    @classmethod
    def exists(cls, place_id: str) -> bool:
        """Check if a lead with this place_id already exists."""
        return cls.query.filter_by(place_id=place_id).first() is not None
