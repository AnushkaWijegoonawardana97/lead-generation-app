"""
Claude Prompt Generator Service

Generates prompts for Claude to create sample websites and social media content.
"""
from jinja2 import Template

from config.settings import COMPANY_INFO


class PromptGenerator:
    """Generator for Claude Code prompts to create sample content."""

    # Prompt for generating a landing page
    LANDING_PAGE_PROMPT = """Create a modern, professional single-page landing page for the following business:

## Business Information
- **Business Name:** {{ business_name }}
- **Business Category:** {{ business_category }}
- **Location:** {{ city }}, {{ country }}
- **Google Rating:** {{ rating }} stars{% if review_count %} ({{ review_count }} reviews){% endif %}
{% if phone %}- **Phone:** {{ phone }}{% endif %}
{% if email %}- **Email:** {{ email }}{% endif %}
{% if address %}- **Address:** {{ address }}{% endif %}

## Social Media Links (if available)
{% if facebook %}- Facebook: {{ facebook }}{% endif %}
{% if instagram %}- Instagram: {{ instagram }}{% endif %}
{% if linkedin %}- LinkedIn: {{ linkedin }}{% endif %}
{% if twitter %}- Twitter: {{ twitter }}{% endif %}

## Design Requirements
1. **Hero Section**
   - Eye-catching header with business name
   - Tagline highlighting their {{ rating }}-star rating
   - Call-to-action button (Contact Us / Book Now)
   - Professional background (suggest stock image or gradient)

2. **About Section**
   - Brief introduction to the business
   - Highlight their expertise in {{ business_category }}
   - Mention their location in {{ city }}

3. **Services Section**
   - Create 3-4 relevant services based on their category ({{ business_category }})
   - Use icons and brief descriptions
   - Make it visually appealing

4. **Testimonials Section**
   - Include 2-3 placeholder testimonials
   - Mention their {{ rating }}-star Google rating
   - Add a link to their Google Maps page

5. **Contact Section**
   - Contact form (Name, Email, Phone, Message)
   {% if phone %}- Display phone: {{ phone }}{% endif %}
   {% if address %}- Display address: {{ address }}{% endif %}
   - Google Maps embed placeholder

6. **Footer**
   - Business name and copyright
   - Social media links (if provided)
   - Quick navigation links

## Technical Requirements
- Create a single HTML file with embedded CSS
- Mobile-responsive design (use CSS flexbox/grid)
- Modern color scheme appropriate for {{ business_category }}
- Clean, professional typography
- Smooth scroll behavior
- Hover effects on buttons and links
- Fast loading (minimal external dependencies)

## Style Guidelines
- Use a color palette that fits the {{ business_category }} industry
- Professional and trustworthy appearance
- Clear visual hierarchy
- Adequate white space
- Readable fonts (suggest Google Fonts)

Please generate the complete HTML file with all CSS included."""

    # Prompt for generating a 5-page website structure
    FIVE_PAGE_WEBSITE_PROMPT = """Create a professional 5-page website structure for the following business:

## Business Information
- **Business Name:** {{ business_name }}
- **Business Category:** {{ business_category }}
- **Location:** {{ city }}, {{ country }}
- **Google Rating:** {{ rating }} stars{% if review_count %} ({{ review_count }} reviews){% endif %}
{% if phone %}- **Phone:** {{ phone }}{% endif %}
{% if email %}- **Email:** {{ email }}{% endif %}
{% if address %}- **Address:** {{ address }}{% endif %}

## Pages to Create

### 1. Homepage (index.html)
- Hero section with business name and tagline
- Brief introduction
- Featured services (3-4 cards)
- Testimonials snippet
- Call-to-action sections
- Contact information preview

### 2. About Page (about.html)
- Company story and mission
- Team section (placeholder)
- Why choose us section
- Company values
- Timeline or milestones (optional)

### 3. Services Page (services.html)
- List of services relevant to {{ business_category }}
- Detailed descriptions for each service
- Pricing information (Contact for quote)
- Service benefits
- FAQ section

### 4. Contact Page (contact.html)
- Contact form
- Google Maps embed
- Phone, email, address display
- Business hours
- Social media links

### 5. Gallery/Portfolio Page (gallery.html)
- Showcase of work (placeholder images)
- Before/after examples (if applicable)
- Customer reviews section
- Awards or certifications (placeholder)

## Technical Requirements
- Consistent header and footer across all pages
- Mobile-responsive design
- Navigation menu with active state
- Modern CSS (flexbox/grid)
- Clean, semantic HTML5
- Accessibility considerations

## Style Guidelines
- Professional color scheme for {{ business_category }}
- Consistent typography
- Visual hierarchy
- Engaging imagery suggestions
- Modern UI elements

Please provide the HTML structure and CSS for all 5 pages."""

    # Prompt for social media content
    SOCIAL_MEDIA_PROMPT = """Create a social media content plan and sample posts for the following business:

## Business Information
- **Business Name:** {{ business_name }}
- **Business Category:** {{ business_category }}
- **Location:** {{ city }}, {{ country }}
- **Google Rating:** {{ rating }} stars{% if review_count %} ({{ review_count }} reviews){% endif %}

## Required Content

### 1. Profile Optimization
- Suggested bio for Instagram (150 characters)
- Suggested bio for Facebook (About section)
- Profile description for LinkedIn
- Suggested profile and cover image concepts

### 2. Content Calendar (1 Month)
Create a 4-week content calendar with:
- 3 posts per week
- Mix of content types (educational, promotional, engaging)
- Suggested posting times
- Hashtag strategies

### 3. Sample Posts (10 posts)
Create 10 sample posts including:

**Week 1:**
- Introduction post (Who we are)
- Service highlight post
- Customer testimonial post (placeholder)

**Week 2:**
- Behind-the-scenes post
- Tips/educational content related to {{ business_category }}
- Promotional post

**Week 3:**
- Community engagement post
- Before/after or showcase post
- FAQ post

**Week 4:**
- Customer appreciation post
- Special offer post

For each post include:
- Caption text
- Suggested image/visual description
- Relevant hashtags (10-15)
- Call-to-action

### 4. Story Ideas
- 5 Instagram/Facebook story ideas
- Highlight cover suggestions

### 5. Engagement Strategy
- Response templates for common questions
- Comment reply suggestions
- DM templates for inquiries

## Tone and Style
- Professional yet approachable
- Highlight {{ rating }}-star rating when appropriate
- Local focus on {{ city }}, {{ country }}
- Industry-appropriate language for {{ business_category }}

Please provide comprehensive content ready to use."""

    def __init__(self):
        self.company = COMPANY_INFO

    def generate_landing_page_prompt(self, lead: dict) -> str:
        """
        Generate a Claude prompt for creating a landing page.

        Args:
            lead: Lead dictionary with business information

        Returns:
            Formatted prompt string
        """
        template = Template(self.LANDING_PAGE_PROMPT)

        context = self._prepare_context(lead)
        return template.render(**context)

    def generate_five_page_prompt(self, lead: dict) -> str:
        """
        Generate a Claude prompt for creating a 5-page website.

        Args:
            lead: Lead dictionary with business information

        Returns:
            Formatted prompt string
        """
        template = Template(self.FIVE_PAGE_WEBSITE_PROMPT)

        context = self._prepare_context(lead)
        return template.render(**context)

    def generate_social_media_prompt(self, lead: dict) -> str:
        """
        Generate a Claude prompt for creating social media content.

        Args:
            lead: Lead dictionary with business information

        Returns:
            Formatted prompt string
        """
        template = Template(self.SOCIAL_MEDIA_PROMPT)

        context = self._prepare_context(lead)
        return template.render(**context)

    def _prepare_context(self, lead: dict) -> dict:
        """Prepare template context from lead data."""
        return {
            "business_name": lead.get("business_name", "Business Name"),
            "business_category": lead.get("business_category", "Local Business"),
            "city": lead.get("city", "City"),
            "country": lead.get("country", "Country"),
            "rating": lead.get("google_rating", "5"),
            "review_count": lead.get("review_count"),
            "phone": lead.get("phone"),
            "email": lead.get("email"),
            "address": lead.get("address"),
            "facebook": lead.get("facebook"),
            "instagram": lead.get("instagram"),
            "linkedin": lead.get("linkedin"),
            "twitter": lead.get("twitter"),
        }

    def generate_all_prompts(self, lead: dict) -> dict:
        """
        Generate all Claude prompts for a lead.

        Args:
            lead: Lead dictionary with business information

        Returns:
            Dictionary with all prompt types
        """
        return {
            "landing_page": {
                "type": "claude_prompt_landing",
                "content": self.generate_landing_page_prompt(lead),
            },
            "five_page_website": {
                "type": "claude_prompt_five_page",
                "content": self.generate_five_page_prompt(lead),
            },
            "social_media": {
                "type": "claude_prompt_social",
                "content": self.generate_social_media_prompt(lead),
            },
        }


def generate_prompts_for_lead(lead: dict) -> dict:
    """Convenience function to generate all prompts for a lead."""
    generator = PromptGenerator()
    return generator.generate_all_prompts(lead)
