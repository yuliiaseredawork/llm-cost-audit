---
id: kb-028
title: Export Time Entries to CSV
tags: [exports, csv, data]
---

# Export Time Entries to CSV

CSV exports provide raw time-entry data for analysis or migration. Creating an export does not lock or modify the workspace.

## Steps

Open **Reports → Export**, choose **CSV**, set dates, projects, users, and time zone, then click **Create export**. When the file appears under **Recent exports**, click **Download**. Preparation normally completes within 15 minutes.

## Limits and timing

Free exports cover at most 90 days and 10,000 rows. Paid exports cover at most 366 days and 100,000 rows. Files use UTF-8, timestamps use ISO 8601, and duration is stored in minutes. Download links expire after 24 hours.

## Troubleshooting

For **Too many rows**, split the range by month or project. If characters display incorrectly, import the file explicitly as UTF-8. An expired link cannot be restored; click **Create again** to generate a fresh export.

> Pricing reference: Free is $0; Basic is $6 per user monthly or $60 annually; Pro is $10 monthly or $96 annually; Business is $16 monthly or $156 annually. Taxes are calculated separately.

After any change, refresh the page and verify the result in the named section. Permission changes apply immediately, while external integrations and reports can take their stated sync interval. Before a bulk action, download a control CSV and record the selected filters so you can compare the result without altering source entries.

If the problem continues, open **Help → Contact support**. Include the workspace ID, exact time with time zone, page name, and complete error text. Technical support responds within 3 business days; billing support responds within 2 business days. Never send a password, CVC, full card number, SAML response, or OAuth token.
