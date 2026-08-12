---
id: kb-031
title: Request a Complete Workspace Data Copy
tags: [exports, data, owner]
---

# Request a Complete Workspace Data Copy

The Owner can request a complete workspace archive before cancellation, migration, or deletion. Archive preparation does not stop normal team activity.

## Steps

Open **Settings → Data → Full export**, click **Create archive**, and confirm with a password or SSO. The ZIP contains CSV files for entries, users, projects, tasks, and the audit log when available. The Owner receives a download email.

## Limits and timing

A full archive can take up to 3 days to prepare and remains downloadable for 7 days. Only one request can run at a time. Acme does not store file attachments, so none appear in the archive. Timestamps use UTC.

## Troubleshooting

If the link expires, create a new request. A canceled request usually means the requester no longer has the Owner role. For urgent reporting, use **Reports → Export → CSV** instead because a full archive may require all 3 days.

> Pricing reference: Free is $0; Basic is $6 per user monthly or $60 annually; Pro is $10 monthly or $96 annually; Business is $16 monthly or $156 annually. Taxes are calculated separately.

After any change, refresh the page and verify the result in the named section. Permission changes apply immediately, while external integrations and reports can take their stated sync interval. Before a bulk action, download a control CSV and record the selected filters so you can compare the result without altering source entries.

If the problem continues, open **Help → Contact support**. Include the workspace ID, exact time with time zone, page name, and complete error text. Technical support responds within 3 business days; billing support responds within 2 business days. Never send a password, CVC, full card number, SAML response, or OAuth token.
