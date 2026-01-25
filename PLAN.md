# Lead Generation Application - Project Plan

## 1. Project Overview

A Python/Flask-based lead generation application that automatically finds local businesses from 6 target countries that have good Google ratings but lack a proper website. The system generates personalized outreach campaigns (email and WhatsApp) to offer web development and social media services.

---

## 2. Company Information

| Field | Value |
|-------|-------|
| **Company Name** | Helixya |
| **Contact Email** | TBD - To be configured |
| **Contact Phone** | TBD - To be configured |
| **WhatsApp** | TBD - To be configured |
| **Website** | TBD - To be configured |

---

## 3. Target Countries

| # | Country | Daily Leads | Sample Cities |
|---|---------|-------------|---------------|
| 1 | Sri Lanka | 1 | Colombo, Kandy, Galle |
| 2 | United States | 1 | New York, Los Angeles, Miami, Houston |
| 3 | United Kingdom | 1 | London, Manchester, Birmingham |
| 4 | Dubai (UAE) | 1 | Dubai, Abu Dhabi |
| 5 | Australia | 1 | Sydney, Melbourne, Brisbane |
| 6 | Canada | 1 | Toronto, Vancouver, Montreal |

**Total Daily Leads: 6 businesses**

---

## 4. Lead Criteria

### Must Have:
- Google Business rating: **3.0+ stars** (above 3)
- Minimum number of reviews: **No minimum** (any number of reviews)
- Contact information available (phone, email, or social media)
- Business categories: **All categories allowed** (no restrictions)

### Target Businesses (one of these conditions):
- No website at all
- Website link is broken/404
- Low-quality website (basic indicators: no SSL, not mobile-friendly, very basic template)

### Target Cities:
Any major cities in each country (system will rotate through major cities automatically)

---

## 5. Data Points to Collect

| Field | Required | Description |
|-------|----------|-------------|
| Business Name | Yes | Official business name |
| Business Category | Yes | Type of business (restaurant, salon, etc.) |
| Google Rating | Yes | Star rating (1-5) |
| Review Count | Yes | Number of Google reviews |
| Address | Yes | Full business address |
| Country | Yes | Target country |
| City | Yes | City/locality |
| Phone Number | Yes | Primary contact number |
| WhatsApp Number | If available | WhatsApp contact (may be same as phone) |
| Email | If available | Business email |
| Website URL | If exists | Current website (or null) |
| Website Status | Yes | none/broken/low_quality |
| Facebook | If available | Facebook page URL |
| Instagram | If available | Instagram profile URL |
| LinkedIn | If available | LinkedIn page URL |
| Google Maps URL | Yes | Direct link to Google Maps listing |
| Date Found | Yes | Date lead was discovered |
| Outreach Status | Yes | pending/contacted/responded/converted |

---

## 6. Services to Pitch

### Package Offerings:

#### 1. Single-Page Landing Page
- One-page modern website
- Mobile responsive
- Contact form
- Basic SEO
- **Price: Contact for pricing** (to be configured later)

#### 2. 5-Page Website Package
- Homepage
- About Page
- Services Page
- Contact Page
- Additional page (client's choice)
- Mobile responsive
- Basic SEO
- **Price: Contact for pricing** (to be configured later)

#### 3. Business Application
- Custom web/mobile application
- Based on business requirements
- **Price: Contact for pricing**

#### 4. Social Media Package
- Social media setup/optimization
- Content calendar
- Management services
- **Price: Contact for pricing** (to be configured later)

#### 5. Custom Solutions
- Custom website requirements
- Custom application development
- Custom social media campaigns
- **Price: Based on requirements**

---

## 7. Technical Architecture

### 7.1 Tech Stack
- **Backend:** Python 3.x, Flask
- **Database:** SQLite (lightweight, no setup required)
- **Frontend Dashboard:** Flask templates with Bootstrap/Tailwind CSS
- **Scraping:** Selenium/Playwright + BeautifulSoup (for Google Maps)
- **CLI:** Click or argparse
- **Authentication:** Flask-Login (simple username/password)

### 7.2 Project Structure
```
lead-generation-app/
├── app/
│   ├── __init__.py
│   ├── models/
│   │   ├── __init__.py
│   │   └── lead.py
│   ├── routes/
│   │   ├── __init__.py
│   │   ├── dashboard.py
│   │   └── api.py
│   ├── services/
│   │   ├── __init__.py
│   │   ├── scraper.py
│   │   ├── website_analyzer.py
│   │   ├── email_generator.py
│   │   └── prompt_generator.py
│   ├── templates/
│   │   ├── base.html
│   │   ├── dashboard.html
│   │   ├── lead_detail.html
│   │   └── email_templates/
│   └── static/
│       ├── css/
│       └── js/
├── cli/
│   ├── __init__.py
│   └── commands.py
├── config/
│   ├── __init__.py
│   ├── settings.py
│   └── countries.py
├── data/
│   └── leads.db
├── output/
│   ├── emails/
│   ├── whatsapp/
│   └── prompts/
├── tests/
├── requirements.txt
├── run.py
├── cli.py
└── README.md
```

### 7.3 Core Components

#### A. Lead Scraper (`services/scraper.py`)
- Uses Google Maps search
- Rotates search queries by business category
- Handles rate limiting and anti-bot measures
- Filters by rating and website status

#### B. Website Analyzer (`services/website_analyzer.py`)
- Checks if website exists
- Validates SSL certificate
- Basic quality checks (load time, mobile-friendly indicators)
- Returns website status: none/broken/low_quality

#### C. Email Generator (`services/email_generator.py`)
- Generates personalized email templates
- Includes business-specific details
- Covers all service offerings

#### D. Prompt Generator (`services/prompt_generator.py`)
- Generates Claude-compatible prompts
- Creates prompts for sample landing pages
- Creates prompts for social media campaigns
- Includes all collected business data

#### E. Dashboard (`routes/dashboard.py`)
- View all leads
- Filter by country, date, status
- View lead details
- View generated emails/prompts
- Mark outreach status

---

## 8. CLI Commands

```bash
# Run daily lead generation for all countries
python cli.py run-daily

# Run for specific country
python cli.py run --country "Sri Lanka"

# Generate emails for today's leads
python cli.py generate-emails --date today

# Generate Claude prompts for leads
python cli.py generate-prompts --date today

# Start the dashboard
python cli.py dashboard

# Export leads to CSV
python cli.py export --format csv --date-range "2024-01-01:2024-01-31"
```

---

## 9. Google Maps Scraping Strategy

### Approach (Free, No API):
1. Use Selenium/Playwright to automate Google Maps searches
2. Search query pattern: `{business_type} in {city}, {country}`
3. Extract business details from search results
4. Click into each business for full details
5. Check website link status

### Business Categories to Search (rotating daily):
- Restaurants
- Salons & Spas
- Retail Stores
- Fitness Centers
- Medical Clinics
- Real Estate Agencies
- Auto Services
- Home Services
- Professional Services
- Hospitality

### Anti-Detection Measures:
- Random delays between requests
- Rotate user agents
- Use headless browser with stealth mode
- Limit requests per session
- Handle CAPTCHAs gracefully (pause and alert)

---

## 10. Email Template Structure

### Template Variables:
- `{{business_name}}`
- `{{owner_name}}` (if available)
- `{{business_category}}`
- `{{city}}`
- `{{country}}`
- `{{rating}}`
- `{{review_count}}`
- `{{website_status_message}}`
- `{{sender_name}}`
- `{{sender_company}}`
- `{{sender_email}}`
- `{{sender_phone}}`

### Email Sections:
1. Personalized greeting
2. Observation about their business (rating, no website)
3. Value proposition
4. Service offerings overview
5. Call to action
6. Contact information

---

## 11. Claude Prompt Template Structure

### For Landing Page Generation:
```
Generate a modern, professional single-page landing page for:

Business Details:
- Name: {{business_name}}
- Category: {{business_category}}
- Location: {{city}}, {{country}}
- Rating: {{rating}} stars ({{review_count}} reviews)
- Phone: {{phone}}
- Email: {{email}}

Design Requirements:
- Modern, clean design
- Mobile-responsive
- Include hero section with business name
- Services/offerings section
- Testimonials section (placeholder)
- Contact form
- Footer with contact details and social links

Social Media Links:
{{social_media_links}}
```

---

## 12. Dashboard Features

### Authentication:
- **Required:** Yes
- Simple username/password login
- Default credentials: `admin` / `admin` (change on first login)
- Session-based authentication using Flask-Login

### Views:
1. **Dashboard Home** - Summary stats, recent leads
2. **All Leads** - Paginated list with filters
3. **Lead Detail** - Full information, generated content
4. **Country View** - Leads by country
5. **Reports** - Statistics and trends

### Actions:
- View lead details
- Generate/regenerate emails
- Generate/regenerate Claude prompts
- Update outreach status
- Export leads
- Add notes to leads

---

## 13. Data Storage

### SQLite Tables:
1. **leads** - Main lead information
2. **outreach_history** - Track all outreach attempts
3. **generated_content** - Store emails and prompts
4. **search_history** - Track what's been searched to avoid duplicates

---

## 14. Confirmed Requirements

| Requirement | Value | Status |
|-------------|-------|--------|
| Company Name | Helixya | Confirmed |
| Contact Details | To be configured in settings | Pending |
| Package Pricing | Contact for pricing (configurable later) | Confirmed |
| Min Google Rating | 3.0+ stars | Confirmed |
| Min Reviews | No minimum | Confirmed |
| Target Cities | Any major cities (rotating) | Confirmed |
| Business Categories | All categories | Confirmed |
| Dashboard Auth | Yes - username/password | Confirmed |

---

## 15. Implementation Phases

### Phase 1: Core Setup
- [ ] Project structure setup
- [ ] Database models and migrations
- [ ] Configuration management
- [ ] Basic CLI framework

### Phase 2: Lead Scraping
- [ ] Google Maps scraper implementation
- [ ] Website analyzer
- [ ] Lead storage
- [ ] Duplicate detection

### Phase 3: Content Generation
- [ ] Email template engine
- [ ] WhatsApp message generator
- [ ] Claude prompt generator
- [ ] Content storage

### Phase 4: Dashboard
- [ ] Flask routes and templates
- [ ] Lead listing and filtering
- [ ] Lead detail view
- [ ] Status management

### Phase 5: Polish & Testing
- [ ] Error handling
- [ ] Logging
- [ ] Documentation
- [ ] Testing

---

## 16. Risk Considerations

1. **Google Maps Scraping**: May be blocked; need robust error handling
2. **Rate Limiting**: Need to be careful not to trigger blocks
3. **Data Accuracy**: Contact info may be incomplete
4. **Legal Considerations**: Ensure compliance with local laws regarding cold outreach

---

## 17. Future Enhancements (Out of Scope for MVP)

- Automated email sending
- CRM integration
- Lead scoring system
- A/B testing for email templates
- Analytics dashboard
- Team collaboration features

---

---

*Document Version: 1.1*
*Created: January 2025*
*Last Updated: January 2025*
*Status: Ready for Implementation - Core requirements confirmed*
