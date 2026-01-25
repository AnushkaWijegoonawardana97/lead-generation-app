"""
Dashboard routes for viewing and managing leads.
"""
from datetime import datetime, timedelta
from flask import Blueprint, render_template, request, redirect, url_for, flash, jsonify
from flask_login import login_required
from app import db
from app.models.lead import Lead
from app.models.content import GeneratedContent
from app.models.outreach import OutreachHistory
from app.services.email_generator import EmailGenerator
from app.services.prompt_generator import PromptGenerator
from config.countries import get_country_list

dashboard_bp = Blueprint("dashboard", __name__)


@dashboard_bp.route("/")
@login_required
def index():
    """Dashboard home page with summary stats."""
    # Get statistics
    total_leads = Lead.query.count()
    pending = Lead.query.filter_by(outreach_status="pending").count()
    contacted = Lead.query.filter_by(outreach_status="contacted").count()
    responded = Lead.query.filter_by(outreach_status="responded").count()
    converted = Lead.query.filter_by(outreach_status="converted").count()

    # Today's leads
    today = datetime.utcnow().date()
    today_leads = Lead.query.filter(db.func.date(Lead.date_found) == today).all()

    # Recent leads
    recent_leads = Lead.query.order_by(Lead.date_found.desc()).limit(10).all()

    # Leads by country
    country_stats = db.session.query(
        Lead.country, db.func.count(Lead.id)
    ).group_by(Lead.country).all()

    return render_template(
        "dashboard/index.html",
        total_leads=total_leads,
        pending=pending,
        contacted=contacted,
        responded=responded,
        converted=converted,
        today_leads=today_leads,
        recent_leads=recent_leads,
        country_stats=country_stats,
    )


@dashboard_bp.route("/leads")
@login_required
def leads_list():
    """List all leads with filtering."""
    page = request.args.get("page", 1, type=int)
    per_page = request.args.get("per_page", 20, type=int)
    country = request.args.get("country")
    status = request.args.get("status")
    search = request.args.get("search")

    query = Lead.query

    if country:
        query = query.filter_by(country=country)
    if status:
        query = query.filter_by(outreach_status=status)
    if search:
        query = query.filter(Lead.business_name.ilike(f"%{search}%"))

    leads = query.order_by(Lead.date_found.desc()).paginate(
        page=page, per_page=per_page, error_out=False
    )

    countries = get_country_list()
    statuses = ["pending", "contacted", "responded", "converted", "rejected"]

    return render_template(
        "dashboard/leads.html",
        leads=leads,
        countries=countries,
        statuses=statuses,
        current_country=country,
        current_status=status,
        search=search,
    )


@dashboard_bp.route("/leads/<int:lead_id>")
@login_required
def lead_detail(lead_id):
    """View lead details and generated content."""
    lead = Lead.query.get_or_404(lead_id)

    # Get generated content
    emails = GeneratedContent.query.filter_by(
        lead_id=lead_id, content_type="email"
    ).order_by(GeneratedContent.created_at.desc()).all()

    whatsapp = GeneratedContent.query.filter_by(
        lead_id=lead_id, content_type="whatsapp"
    ).order_by(GeneratedContent.created_at.desc()).all()

    prompts = GeneratedContent.query.filter(
        GeneratedContent.lead_id == lead_id,
        GeneratedContent.content_type.like("claude_prompt_%")
    ).order_by(GeneratedContent.created_at.desc()).all()

    # Get outreach history
    history = OutreachHistory.query.filter_by(lead_id=lead_id).order_by(
        OutreachHistory.sent_at.desc()
    ).all()

    return render_template(
        "dashboard/lead_detail.html",
        lead=lead,
        emails=emails,
        whatsapp=whatsapp,
        prompts=prompts,
        history=history,
    )


@dashboard_bp.route("/leads/<int:lead_id>/update-status", methods=["POST"])
@login_required
def update_lead_status(lead_id):
    """Update lead outreach status."""
    lead = Lead.query.get_or_404(lead_id)
    new_status = request.form.get("status")

    if new_status in ["pending", "contacted", "responded", "converted", "rejected"]:
        lead.outreach_status = new_status
        if new_status == "contacted" and not lead.date_contacted:
            lead.date_contacted = datetime.utcnow()
        db.session.commit()
        flash(f"Status updated to {new_status}", "success")
    else:
        flash("Invalid status", "error")

    return redirect(url_for("dashboard.lead_detail", lead_id=lead_id))


@dashboard_bp.route("/leads/<int:lead_id>/add-note", methods=["POST"])
@login_required
def add_note(lead_id):
    """Add note to a lead."""
    lead = Lead.query.get_or_404(lead_id)
    note = request.form.get("note")

    if note:
        if lead.notes:
            lead.notes += f"\n\n[{datetime.utcnow().strftime('%Y-%m-%d %H:%M')}]\n{note}"
        else:
            lead.notes = f"[{datetime.utcnow().strftime('%Y-%m-%d %H:%M')}]\n{note}"
        db.session.commit()
        flash("Note added", "success")

    return redirect(url_for("dashboard.lead_detail", lead_id=lead_id))


@dashboard_bp.route("/leads/<int:lead_id>/generate-email", methods=["POST"])
@login_required
def generate_email(lead_id):
    """Generate new email content for a lead."""
    lead = Lead.query.get_or_404(lead_id)
    generator = EmailGenerator()

    email = generator.generate_email(lead.to_dict(), lead.website_status)
    content = GeneratedContent(
        lead_id=lead.id,
        content_type="email",
        subject=email["subject"],
        content=email["body"],
    )
    db.session.add(content)
    db.session.commit()

    flash("Email generated", "success")
    return redirect(url_for("dashboard.lead_detail", lead_id=lead_id))


@dashboard_bp.route("/leads/<int:lead_id>/generate-whatsapp", methods=["POST"])
@login_required
def generate_whatsapp(lead_id):
    """Generate new WhatsApp message for a lead."""
    lead = Lead.query.get_or_404(lead_id)
    generator = EmailGenerator()

    whatsapp = generator.generate_whatsapp(lead.to_dict(), lead.website_status)
    content = GeneratedContent(
        lead_id=lead.id,
        content_type="whatsapp",
        content=whatsapp["message"],
    )
    db.session.add(content)
    db.session.commit()

    flash("WhatsApp message generated", "success")
    return redirect(url_for("dashboard.lead_detail", lead_id=lead_id))


@dashboard_bp.route("/leads/<int:lead_id>/generate-prompt", methods=["POST"])
@login_required
def generate_prompt(lead_id):
    """Generate Claude prompt for a lead."""
    lead = Lead.query.get_or_404(lead_id)
    prompt_type = request.form.get("prompt_type", "landing")
    generator = PromptGenerator()

    if prompt_type == "landing":
        prompt = generator.generate_landing_page_prompt(lead.to_dict())
    elif prompt_type == "five_page":
        prompt = generator.generate_five_page_prompt(lead.to_dict())
    elif prompt_type == "social":
        prompt = generator.generate_social_media_prompt(lead.to_dict())
    else:
        flash("Invalid prompt type", "error")
        return redirect(url_for("dashboard.lead_detail", lead_id=lead_id))

    content = GeneratedContent(
        lead_id=lead.id,
        content_type=f"claude_prompt_{prompt_type}",
        content=prompt,
    )
    db.session.add(content)
    db.session.commit()

    flash(f"Claude prompt ({prompt_type}) generated", "success")
    return redirect(url_for("dashboard.lead_detail", lead_id=lead_id))


@dashboard_bp.route("/leads/<int:lead_id>/delete", methods=["POST"])
@login_required
def delete_lead(lead_id):
    """Delete a lead."""
    lead = Lead.query.get_or_404(lead_id)
    db.session.delete(lead)
    db.session.commit()
    flash(f"Lead '{lead.business_name}' deleted", "success")
    return redirect(url_for("dashboard.leads_list"))


@dashboard_bp.route("/countries/<country>")
@login_required
def country_leads(country):
    """View leads for a specific country."""
    page = request.args.get("page", 1, type=int)
    leads = Lead.query.filter_by(country=country).order_by(
        Lead.date_found.desc()
    ).paginate(page=page, per_page=20, error_out=False)

    return render_template(
        "dashboard/country.html",
        country=country,
        leads=leads,
    )


@dashboard_bp.route("/settings")
@login_required
def settings():
    """Settings page."""
    from config.settings import COMPANY_INFO, PACKAGES, LEAD_CRITERIA

    return render_template(
        "dashboard/settings.html",
        company=COMPANY_INFO,
        packages=PACKAGES,
        criteria=LEAD_CRITERIA,
    )
