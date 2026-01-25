"""
Outreach history model for tracking contact attempts.
"""
from datetime import datetime
from app import db


class OutreachHistory(db.Model):
    """Model for tracking outreach attempts."""

    __tablename__ = "outreach_history"

    id = db.Column(db.Integer, primary_key=True)
    lead_id = db.Column(db.Integer, db.ForeignKey("leads.id"), nullable=False)

    # Outreach details
    outreach_type = db.Column(db.String(20))  # email, whatsapp, phone, other
    status = db.Column(db.String(20))  # sent, delivered, opened, replied, bounced
    subject = db.Column(db.String(255))
    message = db.Column(db.Text)
    response = db.Column(db.Text)

    # Timestamps
    sent_at = db.Column(db.DateTime, default=datetime.utcnow)
    response_at = db.Column(db.DateTime)

    # Notes
    notes = db.Column(db.Text)

    def __repr__(self):
        return f"<OutreachHistory {self.id} - {self.outreach_type}>"

    def to_dict(self):
        """Convert to dictionary."""
        return {
            "id": self.id,
            "lead_id": self.lead_id,
            "outreach_type": self.outreach_type,
            "status": self.status,
            "subject": self.subject,
            "message": self.message,
            "response": self.response,
            "sent_at": self.sent_at.isoformat() if self.sent_at else None,
            "response_at": self.response_at.isoformat() if self.response_at else None,
            "notes": self.notes,
        }
