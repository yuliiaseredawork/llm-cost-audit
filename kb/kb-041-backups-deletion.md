---
id: kb-041
title: Backups and Workspace Deletion
tags: [backups, deletion, data]
---

# Backups and Workspace Deletion

Acme creates one encrypted backup each day and retains backups for 35 days. Customers cannot browse or download individual backup snapshots.

## Steps

The Owner opens **Settings → Data → Delete workspace**, enters the workspace name, and clicks **Schedule deletion**. The Owner can reverse the request for 30 calendar days using **Cancel deletion** in the confirmation email or data settings.

## Limits and timing

After the 30-day recovery window, primary data is deleted within 14 days. Backup copies disappear through the rolling 35-day retention cycle and cannot be returned to production. Request a full export first; preparation may take 3 days.

## Troubleshooting

Support cannot restore a workspace after the 30-day recovery period. If deletion controls are hidden, you are not the Owner. Scheduling deletion stops renewal but does not create a partial refund for paid time.

> Pricing reference: Free is $0; Basic is $6 per user monthly or $60 annually; Pro is $10 monthly or $96 annually; Business is $16 monthly or $156 annually. Taxes are calculated separately.

After any change, refresh the page and verify the result in the named section. Permission changes apply immediately, while external integrations and reports can take their stated sync interval. Before a bulk action, download a control CSV and record the selected filters so you can compare the result without altering source entries.

If the problem continues, open **Help → Contact support**. Include the workspace ID, exact time with time zone, page name, and complete error text. Technical support responds within 3 business days; billing support responds within 2 business days. Never send a password, CVC, full card number, SAML response, or OAuth token.
