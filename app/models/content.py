"""
Generated content model for storing emails, WhatsApp messages, and Claude prompts.
"""
from datetime import datetime
from app import db


class GeneratedContent(db.Model):
    """Model for storing generated content (emails, prompts, etc.)."""

    __tablename__ = "generated_content"

    id = db.Column(db.Integer, primary_key=True)
    lead_id = db.Column(db.Integer, db.ForeignKey("leads.id"), nullable=False)

    # Content type
    content_type = db.Column(
        db.String(30)
    )  # email, whatsapp, claude_prompt_landing, claude_prompt_social

    # Content
    subject = db.Column(db.String(255))  # For emails
    content = db.Column(db.Text, nullable=False)

    # Metadata
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    def __repr__(self):
        return f"<GeneratedContent {self.id} - {self.content_type}>"

    def to_dict(self):
        """Convert to dictionary."""
        return {
            "id": self.id,
            "lead_id": self.lead_id,
            "content_type": self.content_type,
            "subject": self.subject,
            "content": self.content,
            "created_at": self.created_at.isoformat() if self.created_at else None,
        }

    @classmethod
    def get_for_lead(cls, lead_id: int, content_type: str = None):
        """Get generated content for a lead."""
        query = cls.query.filter_by(lead_id=lead_id)
        if content_type:
            query = query.filter_by(content_type=content_type)
        return query.order_by(cls.created_at.desc()).all()
