#!/usr/bin/env python3
"""
Lead Generation CLI Entry Point

Usage:
    python cli.py [command] [options]

Commands:
    run-daily         Run daily lead generation for all countries
    run               Run lead generation for a specific country
    generate-emails   Generate email and WhatsApp content
    generate-prompts  Generate Claude prompts for leads
    dashboard         Start the web dashboard
    export            Export leads to CSV or JSON
    list              List leads in the database
    stats             Show statistics

Examples:
    python cli.py run-daily
    python cli.py run --country "Sri Lanka" --city Colombo
    python cli.py generate-emails --date today
    python cli.py generate-prompts --lead-id 1 --type landing
    python cli.py dashboard --port 5000
    python cli.py export --format csv
"""
from cli.commands import cli

if __name__ == "__main__":
    cli()
