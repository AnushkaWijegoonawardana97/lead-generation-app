# Interview Questions - Lead Generation App

## Status: COMPLETED

All critical questions have been answered. The application has been built.

---

## Answers Received

| Question | Answer |
|----------|--------|
| Company/brand name | **Helixya** |
| Package pricing | **Contact for pricing** (to be configured later) |
| Minimum Google rating | **3.0+ stars** (above 3) |
| Minimum reviews | **No minimum** |
| Target cities | **Any city** (system rotates through major cities) |
| Business categories | **All allowed** |
| Dashboard authentication | **Yes** (username/password) |
| Contact details | **Placeholders** (to be configured in settings.py) |

---

## Configuration File

To update company contact details, edit: `config/settings.py`

```python
COMPANY_INFO = {
    "name": "Helixya",
    "email": "contact@helixya.com",  # Update this
    "phone": "+1-XXX-XXX-XXXX",  # Update this
    "whatsapp": "+1-XXX-XXX-XXXX",  # Update this
    "website": "https://helixya.com",  # Update this
    "sender_name": "Team Helixya",  # Update this
}
```

---

## Original Questions (For Reference)

### Business Information (For Email Templates)

1. **What is your company/brand name?**
   - Answer: Helixya

2. **What contact information should be included in emails?**
   - Answer: Using placeholders (to be configured)

3. **What are your package prices?**
   - Answer: "Contact for pricing" (to be updated later)

### Lead Criteria

4. **What minimum Google rating should a business have?**
   - Answer: 3.0+ stars

5. **What minimum number of reviews should a business have?**
   - Answer: No minimum

6. **Any specific business categories/industries to focus on?**
   - Answer: All types allowed

7. **Any business categories to AVOID?**
   - Answer: None

### Technical Preferences

8. **For specific cities in each country, do you have preferences?**
   - Answer: Any city (system rotates through major cities)

9. **Do you want the dashboard to have authentication (login)?**
   - Answer: Yes, with username/password

10. **How should the CLI script be scheduled?**
    - Answer: Manual run (can be automated with cron)

---

*Implementation complete. See README.md for usage instructions.*
