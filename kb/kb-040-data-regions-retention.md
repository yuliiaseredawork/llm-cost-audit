---
id: kb-040
title: Data Regions and Retention Periods
tags: [data, retention, security]
---

# Data Regions and Retention Periods

When creating a workspace, the Owner chooses **United States (Virginia)** or **European Union (Frankfurt)**. The region cannot be changed through self-service later.

## Steps

View the current location under **Settings → Data → Storage region**. To request a move, use **Help → Contact support**. Support evaluates the request within 5 business days. An approved migration can require a read-only window of up to 4 hours.

## Limits and timing

Detailed history remains 90 days on Free, 3 years on Basic, and 7 years on Pro or Business. Encrypted backups are created daily and kept for 35 days. The selected region applies to the primary database and its backups.

## Troubleshooting

A region move is not automatic and may require a new workspace. Request a full archive first; it can take 3 days and remains available for 7 days. Do not delete the source until support confirms completion in writing.

> Pricing reference: Free is $0; Basic is $6 per user monthly or $60 annually; Pro is $10 monthly or $96 annually; Business is $16 monthly or $156 annually. Taxes are calculated separately.

After any change, refresh the page and verify the result in the named section. Permission changes apply immediately, while external integrations and reports can take their stated sync interval. Before a bulk action, download a control CSV and record the selected filters so you can compare the result without altering source entries.

If the problem continues, open **Help → Contact support**. Include the workspace ID, exact time with time zone, page name, and complete error text. Technical support responds within 3 business days; billing support responds within 2 business days. Never send a password, CVC, full card number, SAML response, or OAuth token.
