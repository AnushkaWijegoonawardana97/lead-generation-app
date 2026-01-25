"""
API routes for the dashboard.
"""
from flask import Blueprint, jsonify, request
from flask_login import login_required
from app import db
from app.models.lead import Lead
from app.models.content import GeneratedContent

api_bp = Blueprint("api", __name__)


@api_bp.route("/leads")
@login_required
def get_leads():
    """Get all leads as JSON."""
    country = request.args.get("country")
    status = request.args.get("status")
    limit = request.args.get("limit", 100, type=int)

    query = Lead.query

    if country:
        query = query.filter_by(country=country)
    if status:
        query = query.filter_by(outreach_status=status)

    leads = query.order_by(Lead.date_found.desc()).limit(limit).all()

    return jsonify([lead.to_dict() for lead in leads])


@api_bp.route("/leads/<int:lead_id>")
@login_required
def get_lead(lead_id):
    """Get a specific lead."""
    lead = Lead.query.get_or_404(lead_id)
    return jsonify(lead.to_dict())


@api_bp.route("/leads/<int:lead_id>/content")
@login_required
def get_lead_content(lead_id):
    """Get generated content for a lead."""
    content_type = request.args.get("type")

    query = GeneratedContent.query.filter_by(lead_id=lead_id)
    if content_type:
        query = query.filter_by(content_type=content_type)

    content = query.order_by(GeneratedContent.created_at.desc()).all()

    return jsonify([c.to_dict() for c in content])


@api_bp.route("/stats")
@login_required
def get_stats():
    """Get dashboard statistics."""
    total = Lead.query.count()
    pending = Lead.query.filter_by(outreach_status="pending").count()
    contacted = Lead.query.filter_by(outreach_status="contacted").count()
    responded = Lead.query.filter_by(outreach_status="responded").count()
    converted = Lead.query.filter_by(outreach_status="converted").count()

    country_stats = db.session.query(
        Lead.country, db.func.count(Lead.id)
    ).group_by(Lead.country).all()

    return jsonify({
        "total": total,
        "pending": pending,
        "contacted": contacted,
        "responded": responded,
        "converted": converted,
        "by_country": {country: count for country, count in country_stats},
    })
