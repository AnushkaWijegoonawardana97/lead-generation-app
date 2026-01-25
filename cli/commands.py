"""
CLI Commands for Lead Generation Application

Run with: python cli.py [command]
"""
import click
import json
import csv
from datetime import datetime
from pathlib import Path


@click.group()
def cli():
    """Lead Generation CLI - Find and manage business leads."""
    pass


@cli.command("run-daily")
@click.option("--dry-run", is_flag=True, help="Run without saving to database")
def run_daily(dry_run):
    """Run daily lead generation for all countries."""
    from app import create_app, db
    from app.models.lead import Lead
    from app.models.search_history import SearchHistory
    from app.services.scraper import GoogleMapsScraper
    from app.services.website_analyzer import WebsiteAnalyzer
    from config.countries import get_country_list, get_random_city, get_category_for_day

    app = create_app()

    with app.app_context():
        countries = get_country_list()
        day_number = datetime.now().timetuple().tm_yday
        category = get_category_for_day(day_number)

        click.echo(f"\n{'='*60}")
        click.echo(f"Daily Lead Generation - {datetime.now().strftime('%Y-%m-%d')}")
        click.echo(f"Category: {category}")
        click.echo(f"{'='*60}\n")

        scraper = GoogleMapsScraper()
        analyzer = WebsiteAnalyzer()
        total_leads = 0

        try:
            scraper.start_browser()

            for country in countries:
                click.echo(f"\n[{country}] Searching...")
                city = get_random_city(country)

                # Check if recently searched
                if SearchHistory.was_searched_recently(country, city, category, days=7):
                    click.echo(f"  Skipping - searched recently")
                    continue

                # Search for businesses
                businesses = scraper.find_leads_for_country(
                    country, city=city, category=category, day_number=day_number
                )

                leads_added = 0
                for business in businesses[:1]:  # Take only 1 per country
                    # Check if already exists
                    if business.get("place_id") and Lead.exists(business["place_id"]):
                        click.echo(f"  Skipping duplicate: {business.get('business_name')}")
                        continue

                    # Analyze website
                    website_status = "none"
                    if business.get("website_url"):
                        result = analyzer.analyze(business["website_url"])
                        website_status = result["status"]
                        click.echo(f"  Website status: {website_status}")

                    # Only add if no/bad website
                    if website_status in ["none", "broken", "low_quality"]:
                        if not dry_run:
                            lead = Lead(
                                business_name=business.get("business_name"),
                                business_category=business.get("business_category"),
                                address=business.get("address"),
                                city=city,
                                country=country,
                                google_rating=business.get("google_rating"),
                                review_count=business.get("review_count", 0),
                                google_maps_url=business.get("google_maps_url"),
                                place_id=business.get("place_id"),
                                phone=business.get("phone"),
                                website_url=business.get("website_url"),
                                website_status=website_status,
                            )
                            db.session.add(lead)
                            leads_added += 1

                        click.echo(
                            f"  + Added: {business.get('business_name')} "
                            f"({business.get('google_rating')} stars)"
                        )

                if not dry_run:
                    db.session.commit()
                    SearchHistory.log_search(
                        country, city, category,
                        f"{category} in {city}, {country}",
                        len(businesses), leads_added
                    )

                total_leads += leads_added
                click.echo(f"  Added {leads_added} lead(s) from {city}")

        finally:
            scraper.stop_browser()

        click.echo(f"\n{'='*60}")
        click.echo(f"Total leads added: {total_leads}")
        click.echo(f"{'='*60}\n")


@cli.command("run")
@click.option("--country", "-c", required=True, help="Target country")
@click.option("--city", help="Specific city (random if not provided)")
@click.option("--category", help="Business category")
@click.option("--count", default=1, help="Number of leads to find")
@click.option("--dry-run", is_flag=True, help="Run without saving to database")
def run_single(country, city, category, count, dry_run):
    """Run lead generation for a specific country."""
    from app import create_app, db
    from app.models.lead import Lead
    from app.services.scraper import GoogleMapsScraper
    from app.services.website_analyzer import WebsiteAnalyzer
    from config.countries import get_random_city, get_category_for_day

    app = create_app()

    with app.app_context():
        day_number = datetime.now().timetuple().tm_yday

        if not city:
            city = get_random_city(country)
        if not category:
            category = get_category_for_day(day_number)

        click.echo(f"\nSearching for '{category}' in {city}, {country}...")

        scraper = GoogleMapsScraper()
        analyzer = WebsiteAnalyzer()

        try:
            scraper.start_browser()
            businesses = scraper.find_leads_for_country(
                country, city=city, category=category, day_number=day_number
            )

            leads_added = 0
            for business in businesses[:count]:
                if business.get("place_id") and Lead.exists(business["place_id"]):
                    click.echo(f"Skipping duplicate: {business.get('business_name')}")
                    continue

                website_status = "none"
                if business.get("website_url"):
                    result = analyzer.analyze(business["website_url"])
                    website_status = result["status"]

                if website_status in ["none", "broken", "low_quality"]:
                    if not dry_run:
                        lead = Lead(
                            business_name=business.get("business_name"),
                            business_category=business.get("business_category"),
                            address=business.get("address"),
                            city=city,
                            country=country,
                            google_rating=business.get("google_rating"),
                            review_count=business.get("review_count", 0),
                            google_maps_url=business.get("google_maps_url"),
                            place_id=business.get("place_id"),
                            phone=business.get("phone"),
                            website_url=business.get("website_url"),
                            website_status=website_status,
                        )
                        db.session.add(lead)
                        db.session.commit()
                        leads_added += 1

                    click.echo(
                        f"+ {business.get('business_name')} "
                        f"({business.get('google_rating')} stars, {website_status})"
                    )

        finally:
            scraper.stop_browser()

        click.echo(f"\nAdded {leads_added} lead(s)")


@cli.command("generate-emails")
@click.option("--date", default="today", help="Date to generate for (today, yesterday, or YYYY-MM-DD)")
@click.option("--lead-id", type=int, help="Generate for specific lead ID")
def generate_emails(date, lead_id):
    """Generate email and WhatsApp content for leads."""
    from app import create_app, db
    from app.models.lead import Lead
    from app.models.content import GeneratedContent
    from app.services.email_generator import EmailGenerator

    app = create_app()

    with app.app_context():
        generator = EmailGenerator()

        if lead_id:
            leads = [Lead.query.get(lead_id)]
        elif date == "today":
            leads = Lead.get_today_leads()
        else:
            # Parse date
            from datetime import datetime
            if date == "yesterday":
                target_date = datetime.now().date() - timedelta(days=1)
            else:
                target_date = datetime.strptime(date, "%Y-%m-%d").date()
            leads = Lead.query.filter(db.func.date(Lead.date_found) == target_date).all()

        if not leads:
            click.echo("No leads found for the specified date/criteria")
            return

        click.echo(f"Generating content for {len(leads)} lead(s)...\n")

        for lead in leads:
            if not lead:
                continue

            click.echo(f"Processing: {lead.business_name}")

            # Generate email
            email = generator.generate_email(lead.to_dict(), lead.website_status)
            email_content = GeneratedContent(
                lead_id=lead.id,
                content_type="email",
                subject=email["subject"],
                content=email["body"],
            )
            db.session.add(email_content)

            # Generate WhatsApp
            whatsapp = generator.generate_whatsapp(lead.to_dict(), lead.website_status)
            whatsapp_content = GeneratedContent(
                lead_id=lead.id,
                content_type="whatsapp",
                content=whatsapp["message"],
            )
            db.session.add(whatsapp_content)

            # Save to files
            output_dir = Path("output")

            # Save email
            email_file = output_dir / "emails" / f"{lead.id}_{lead.business_name.replace(' ', '_')}.txt"
            email_file.parent.mkdir(parents=True, exist_ok=True)
            email_file.write_text(email["body"])

            # Save WhatsApp
            wa_file = output_dir / "whatsapp" / f"{lead.id}_{lead.business_name.replace(' ', '_')}.txt"
            wa_file.parent.mkdir(parents=True, exist_ok=True)
            wa_file.write_text(whatsapp["message"])

            click.echo(f"  - Email saved: {email_file}")
            click.echo(f"  - WhatsApp saved: {wa_file}")

        db.session.commit()
        click.echo(f"\nGenerated content for {len(leads)} lead(s)")


@cli.command("generate-prompts")
@click.option("--date", default="today", help="Date to generate for")
@click.option("--lead-id", type=int, help="Generate for specific lead ID")
@click.option("--type", "prompt_type", type=click.Choice(["landing", "five-page", "social", "all"]), default="all")
def generate_prompts(date, lead_id, prompt_type):
    """Generate Claude prompts for leads."""
    from app import create_app, db
    from app.models.lead import Lead
    from app.models.content import GeneratedContent
    from app.services.prompt_generator import PromptGenerator

    app = create_app()

    with app.app_context():
        generator = PromptGenerator()

        if lead_id:
            leads = [Lead.query.get(lead_id)]
        elif date == "today":
            leads = Lead.get_today_leads()
        else:
            from datetime import datetime, timedelta
            if date == "yesterday":
                target_date = datetime.now().date() - timedelta(days=1)
            else:
                target_date = datetime.strptime(date, "%Y-%m-%d").date()
            leads = Lead.query.filter(db.func.date(Lead.date_found) == target_date).all()

        if not leads:
            click.echo("No leads found")
            return

        click.echo(f"Generating prompts for {len(leads)} lead(s)...\n")

        for lead in leads:
            if not lead:
                continue

            click.echo(f"Processing: {lead.business_name}")
            lead_dict = lead.to_dict()
            output_dir = Path("output") / "prompts"
            output_dir.mkdir(parents=True, exist_ok=True)

            prompts_to_generate = []
            if prompt_type in ["landing", "all"]:
                prompts_to_generate.append(("landing", generator.generate_landing_page_prompt))
            if prompt_type in ["five-page", "all"]:
                prompts_to_generate.append(("five_page", generator.generate_five_page_prompt))
            if prompt_type in ["social", "all"]:
                prompts_to_generate.append(("social", generator.generate_social_media_prompt))

            for ptype, gen_func in prompts_to_generate:
                prompt = gen_func(lead_dict)

                # Save to database
                content = GeneratedContent(
                    lead_id=lead.id,
                    content_type=f"claude_prompt_{ptype}",
                    content=prompt,
                )
                db.session.add(content)

                # Save to file
                filename = f"{lead.id}_{lead.business_name.replace(' ', '_')}_{ptype}.md"
                filepath = output_dir / filename
                filepath.write_text(prompt)
                click.echo(f"  - {ptype}: {filepath}")

        db.session.commit()
        click.echo(f"\nGenerated prompts for {len(leads)} lead(s)")


@cli.command("dashboard")
@click.option("--host", default="127.0.0.1", help="Host to bind to")
@click.option("--port", default=5000, help="Port to bind to")
@click.option("--debug/--no-debug", default=True, help="Enable debug mode")
def dashboard(host, port, debug):
    """Start the web dashboard."""
    from app import create_app

    app = create_app()
    click.echo(f"\nStarting dashboard at http://{host}:{port}")
    click.echo("Default login: admin / admin\n")
    app.run(host=host, port=port, debug=debug)


@cli.command("export")
@click.option("--format", "fmt", type=click.Choice(["csv", "json"]), default="csv")
@click.option("--output", "-o", help="Output file path")
@click.option("--status", help="Filter by outreach status")
@click.option("--country", help="Filter by country")
def export_leads(fmt, output, status, country):
    """Export leads to CSV or JSON."""
    from app import create_app
    from app.models.lead import Lead

    app = create_app()

    with app.app_context():
        query = Lead.query

        if status:
            query = query.filter_by(outreach_status=status)
        if country:
            query = query.filter_by(country=country)

        leads = query.all()

        if not leads:
            click.echo("No leads found matching criteria")
            return

        # Default output filename
        if not output:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            output = f"leads_export_{timestamp}.{fmt}"

        if fmt == "csv":
            with open(output, "w", newline="", encoding="utf-8") as f:
                writer = csv.DictWriter(f, fieldnames=leads[0].to_dict().keys())
                writer.writeheader()
                for lead in leads:
                    writer.writerow(lead.to_dict())
        else:
            with open(output, "w", encoding="utf-8") as f:
                json.dump([lead.to_dict() for lead in leads], f, indent=2, default=str)

        click.echo(f"Exported {len(leads)} leads to {output}")


@cli.command("list")
@click.option("--country", help="Filter by country")
@click.option("--status", help="Filter by outreach status")
@click.option("--limit", default=10, help="Number of leads to show")
def list_leads(country, status, limit):
    """List leads in the database."""
    from app import create_app
    from app.models.lead import Lead

    app = create_app()

    with app.app_context():
        query = Lead.query

        if country:
            query = query.filter_by(country=country)
        if status:
            query = query.filter_by(outreach_status=status)

        leads = query.order_by(Lead.date_found.desc()).limit(limit).all()

        if not leads:
            click.echo("No leads found")
            return

        click.echo(f"\n{'='*80}")
        click.echo(f"{'ID':<5} {'Business Name':<30} {'City':<15} {'Rating':<8} {'Status':<10}")
        click.echo(f"{'='*80}")

        for lead in leads:
            click.echo(
                f"{lead.id:<5} {lead.business_name[:28]:<30} {lead.city[:13]:<15} "
                f"{lead.google_rating or 'N/A':<8} {lead.outreach_status:<10}"
            )

        click.echo(f"{'='*80}")
        click.echo(f"Showing {len(leads)} lead(s)")


@cli.command("stats")
def show_stats():
    """Show lead generation statistics."""
    from app import create_app, db
    from app.models.lead import Lead

    app = create_app()

    with app.app_context():
        total = Lead.query.count()
        pending = Lead.query.filter_by(outreach_status="pending").count()
        contacted = Lead.query.filter_by(outreach_status="contacted").count()
        responded = Lead.query.filter_by(outreach_status="responded").count()
        converted = Lead.query.filter_by(outreach_status="converted").count()

        click.echo(f"\n{'='*40}")
        click.echo("Lead Generation Statistics")
        click.echo(f"{'='*40}")
        click.echo(f"Total Leads:     {total}")
        click.echo(f"Pending:         {pending}")
        click.echo(f"Contacted:       {contacted}")
        click.echo(f"Responded:       {responded}")
        click.echo(f"Converted:       {converted}")
        click.echo(f"{'='*40}")

        # By country
        click.echo("\nLeads by Country:")
        countries = db.session.query(
            Lead.country, db.func.count(Lead.id)
        ).group_by(Lead.country).all()

        for country, count in countries:
            click.echo(f"  {country}: {count}")


if __name__ == "__main__":
    cli()
