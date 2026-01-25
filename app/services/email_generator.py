"""
Email and WhatsApp Message Generator Service

Generates personalized outreach messages for leads.
"""
from typing import Optional
from jinja2 import Template

from config.settings import COMPANY_INFO, PACKAGES


class EmailGenerator:
    """Generator for personalized email and WhatsApp messages."""

    # Email template for businesses without a website
    EMAIL_TEMPLATE_NO_WEBSITE = """Subject: {{ subject }}

Dear {{ business_name }} Team,

I came across your business on Google Maps and was impressed by your {{ rating }}-star rating{% if review_count %} with {{ review_count }} reviews{% endif %}. Your customers clearly value the quality of your services!

I noticed that {{ business_name }} doesn't currently have a website, and I wanted to reach out because having a professional online presence could help you attract even more customers in {{ city }}.

At {{ company_name }}, we specialize in creating beautiful, effective websites for local businesses like yours. Here's what we can offer:

**Our Services:**

1. **Single-Page Landing Page**
   - Perfect for showcasing your business
   - Mobile-friendly design
   - Contact form to capture leads
   - {{ packages.landing_page.price }}

2. **5-Page Professional Website**
   - Homepage, About, Services, Contact, and one additional page
   - Complete online presence
   - SEO optimized
   - {{ packages.five_page_website.price }}

3. **Social Media Package**
   - Professional setup and optimization
   - Content calendar
   - Regular engagement
   - {{ packages.social_media.price }}

4. **Custom Solutions**
   - Web applications
   - E-commerce stores
   - Custom requirements welcome

We'd love to create a sample design specifically for {{ business_name }} to show you what's possible. No obligation - just a chance to see how a professional website could work for your business.

Would you be interested in a quick chat to discuss how we can help {{ business_name }} grow online?

Best regards,
{{ sender_name }}
{{ company_name }}
{% if company_email %}Email: {{ company_email }}{% endif %}
{% if company_phone %}Phone: {{ company_phone }}{% endif %}
{% if company_whatsapp %}WhatsApp: {{ company_whatsapp }}{% endif %}
{% if company_website %}Website: {{ company_website }}{% endif %}
"""

    # Email template for businesses with low-quality websites
    EMAIL_TEMPLATE_LOW_QUALITY = """Subject: {{ subject }}

Dear {{ business_name }} Team,

I came across your business on Google Maps and noticed your excellent {{ rating }}-star rating{% if review_count %} with {{ review_count }} reviews{% endif %}. It's clear that your customers appreciate the quality service you provide!

I took a look at your current website and noticed there might be some opportunities to improve your online presence. A modern, mobile-friendly website can significantly impact how potential customers perceive your business and can help convert more visitors into paying customers.

At {{ company_name }}, we help businesses like yours upgrade their online presence. Here's what a website refresh could include:

**Website Upgrade Options:**

1. **Modern Redesign**
   - Fresh, contemporary look
   - Mobile-responsive design
   - Improved user experience
   - Faster loading times

2. **5-Page Professional Website**
   - Complete overhaul
   - SEO optimization
   - Contact forms and booking integration
   - {{ packages.five_page_website.price }}

3. **Additional Services**
   - Social media setup and management
   - Custom web applications
   - E-commerce capabilities

We'd be happy to create a mockup showing how a refreshed website could look for {{ business_name }}. It would be completely free, with no obligation.

Would you be open to a brief conversation about modernizing your online presence?

Best regards,
{{ sender_name }}
{{ company_name }}
{% if company_email %}Email: {{ company_email }}{% endif %}
{% if company_phone %}Phone: {{ company_phone }}{% endif %}
{% if company_whatsapp %}WhatsApp: {{ company_whatsapp }}{% endif %}
{% if company_website %}Website: {{ company_website }}{% endif %}
"""

    # WhatsApp message template (shorter, more casual)
    WHATSAPP_TEMPLATE_NO_WEBSITE = """Hi {{ business_name }} Team!

I found your business on Google Maps - congrats on your {{ rating }}-star rating! Your customers clearly love what you do.

I noticed you don't have a website yet. I'm from {{ company_name }}, and we help local businesses get online with professional websites.

We'd love to create a FREE sample design for {{ business_name }} - no strings attached!

Interested in seeing what we could create for you?

{{ sender_name }}
{{ company_name }}
{% if company_website %}{{ company_website }}{% endif %}"""

    WHATSAPP_TEMPLATE_LOW_QUALITY = """Hi {{ business_name }} Team!

I noticed your business on Google Maps - great {{ rating }}-star rating!

I checked out your website and thought there might be some opportunities to make it even better - more modern, mobile-friendly, and effective at converting visitors.

I'm from {{ company_name }}, and we specialize in website upgrades for local businesses.

Would you be interested in a FREE mockup showing what a refreshed website could look like?

{{ sender_name }}
{{ company_name }}
{% if company_website %}{{ company_website }}{% endif %}"""

    def __init__(self):
        self.company = COMPANY_INFO
        self.packages = PACKAGES

    def generate_email(self, lead: dict, website_status: str = "none") -> dict:
        """
        Generate a personalized email for a lead.

        Args:
            lead: Lead dictionary with business information
            website_status: none, broken, or low_quality

        Returns:
            Dictionary with subject and body
        """
        # Choose template based on website status
        if website_status in ["none", "broken"]:
            template_str = self.EMAIL_TEMPLATE_NO_WEBSITE
            subject = f"A Professional Website for {lead.get('business_name', 'Your Business')}"
        else:
            template_str = self.EMAIL_TEMPLATE_LOW_QUALITY
            subject = f"Website Upgrade Opportunity for {lead.get('business_name', 'Your Business')}"

        template = Template(template_str)

        # Prepare context
        context = {
            "subject": subject,
            "business_name": lead.get("business_name", "Your Business"),
            "rating": lead.get("google_rating", "excellent"),
            "review_count": lead.get("review_count"),
            "city": lead.get("city", "your area"),
            "country": lead.get("country", ""),
            "company_name": self.company["name"],
            "sender_name": self.company["sender_name"],
            "company_email": self.company["email"],
            "company_phone": self.company["phone"],
            "company_whatsapp": self.company["whatsapp"],
            "company_website": self.company["website"],
            "packages": self.packages,
        }

        body = template.render(**context)

        return {
            "subject": subject,
            "body": body.strip(),
            "type": "email",
        }

    def generate_whatsapp(self, lead: dict, website_status: str = "none") -> dict:
        """
        Generate a personalized WhatsApp message for a lead.

        Args:
            lead: Lead dictionary with business information
            website_status: none, broken, or low_quality

        Returns:
            Dictionary with message content
        """
        # Choose template based on website status
        if website_status in ["none", "broken"]:
            template_str = self.WHATSAPP_TEMPLATE_NO_WEBSITE
        else:
            template_str = self.WHATSAPP_TEMPLATE_LOW_QUALITY

        template = Template(template_str)

        # Prepare context
        context = {
            "business_name": lead.get("business_name", "Your Business"),
            "rating": lead.get("google_rating", "excellent"),
            "city": lead.get("city", "your area"),
            "company_name": self.company["name"],
            "sender_name": self.company["sender_name"],
            "company_website": self.company["website"],
        }

        message = template.render(**context)

        return {
            "message": message.strip(),
            "type": "whatsapp",
        }

    def generate_all(self, lead: dict, website_status: str = "none") -> dict:
        """
        Generate both email and WhatsApp messages for a lead.

        Args:
            lead: Lead dictionary with business information
            website_status: none, broken, or low_quality

        Returns:
            Dictionary with email and whatsapp content
        """
        return {
            "email": self.generate_email(lead, website_status),
            "whatsapp": self.generate_whatsapp(lead, website_status),
        }


def generate_outreach_content(lead: dict, website_status: str = "none") -> dict:
    """Convenience function to generate all outreach content."""
    generator = EmailGenerator()
    return generator.generate_all(lead, website_status)
