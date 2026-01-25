# Helixya Lead Generation Application

A Python/Flask-based lead generation application that automatically finds local businesses from 6 target countries that have good Google ratings but lack a proper website. The system generates personalized outreach campaigns (email and WhatsApp) to offer web development and social media services.

## Features

- **Automated Lead Discovery**: Scrapes Google Maps to find businesses without websites
- **Website Analysis**: Analyzes existing websites to identify low-quality ones
- **Email Generation**: Creates personalized email templates for outreach
- **WhatsApp Messages**: Generates WhatsApp-ready messages
- **Claude Prompts**: Generates prompts for creating sample websites with Claude
- **Web Dashboard**: View and manage leads with a modern interface
- **CLI Tools**: Command-line interface for automation

## Target Countries

1. Sri Lanka
2. United States
3. United Kingdom
4. Dubai (UAE)
5. Australia
6. Canada

## Quick Start

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Configure Settings

Edit `config/settings.py` to update your company information:

```python
COMPANY_INFO = {
    "name": "Helixya",
    "email": "your-email@helixya.com",
    "phone": "+1-XXX-XXX-XXXX",
    "whatsapp": "+1-XXX-XXX-XXXX",
    "website": "https://helixya.com",
    "sender_name": "Your Name",
}
```

### 3. Start the Dashboard

```bash
python cli.py dashboard
```

Or:

```bash
python run.py
```

Open http://127.0.0.1:5000 in your browser.

**Default Login:** `admin` / `admin` (change after first login)

### 4. Run Daily Lead Generation

```bash
python cli.py run-daily
```

This will:
- Search for businesses in each target country
- Find businesses with 3.0+ star ratings
- Filter for businesses without websites or with low-quality websites
- Save leads to the database
- Skip duplicates

## CLI Commands

| Command | Description |
|---------|-------------|
| `python cli.py run-daily` | Run daily lead generation for all countries |
| `python cli.py run --country "Sri Lanka"` | Run for a specific country |
| `python cli.py run --country "USA" --city "Miami"` | Run for a specific city |
| `python cli.py generate-emails --date today` | Generate email templates |
| `python cli.py generate-prompts --lead-id 1` | Generate Claude prompts |
| `python cli.py dashboard` | Start web dashboard |
| `python cli.py export --format csv` | Export leads to CSV |
| `python cli.py list` | List recent leads |
| `python cli.py stats` | Show statistics |

## Project Structure

```
lead-generation-app/
├── app/
│   ├── __init__.py          # Flask app factory
│   ├── models/              # Database models
│   ├── routes/              # Flask routes
│   ├── services/            # Business logic
│   └── templates/           # HTML templates
├── cli/
│   └── commands.py          # CLI commands
├── config/
│   ├── settings.py          # App configuration
│   └── countries.py         # Target countries/cities
├── data/
│   └── leads.db             # SQLite database
├── output/
│   ├── emails/              # Generated emails
│   ├── whatsapp/            # Generated WhatsApp messages
│   └── prompts/             # Generated Claude prompts
├── cli.py                   # CLI entry point
├── run.py                   # Dashboard entry point
└── requirements.txt         # Python dependencies
```

## Services Offered

The email templates pitch the following services:

1. **Single-Page Landing Page** - Modern one-page website
2. **5-Page Website Package** - Complete business website
3. **Business Application** - Custom web/mobile apps
4. **Social Media Package** - Social media management
5. **Custom Solutions** - Custom development

## Lead Criteria

- **Minimum Rating**: 3.0+ stars on Google
- **Minimum Reviews**: No minimum
- **Website Status**: None, broken, or low-quality

## Dashboard Features

- View all leads with filtering
- Lead details with contact info
- Generate/view email templates
- Generate/view WhatsApp messages
- Generate Claude prompts for sample websites
- Update outreach status
- Add notes to leads
- Export to CSV/JSON

## Automation (Optional)

To run lead generation automatically each day, add a cron job:

```bash
# Run daily at 9 AM
0 9 * * * cd /path/to/lead-generation-app && python cli.py run-daily >> /var/log/lead-gen.log 2>&1
```

## Important Notes

1. **Google Maps Scraping**: The scraper uses Selenium with anti-detection measures. Be mindful of rate limits.

2. **Chrome Driver**: The application uses `webdriver-manager` to automatically manage ChromeDriver.

3. **Database**: Uses SQLite by default. The database file is created at `data/leads.db`.

4. **Change Default Password**: After first login, change the admin password via the dashboard.

## Troubleshooting

### Chrome Driver Issues

If you encounter Chrome driver issues, ensure Chrome is installed:

```bash
# Ubuntu/Debian
sudo apt-get install chromium-browser

# macOS
brew install --cask google-chrome
```

### Database Reset

To reset the database:

```bash
rm data/leads.db
python -c "from app import create_app, db; app = create_app(); app.app_context().push(); db.create_all()"
```

## License

Private - Helixya

## Support

For issues or questions, contact: contact@helixya.com
