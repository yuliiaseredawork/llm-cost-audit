---
id: kb-044
title: Invite a Team in Bulk
tags: [onboarding, invitations, csv]
---

# Invite a Team in Bulk

An administrator can paste email addresses or upload a CSV. Invitations expire after 7 days and are not billed until accepted.

## Steps

Open **Settings → Members → Invite → Upload CSV**. Use a UTF-8 file with `email`, `role`, and `manager_email` columns. Review the preview and click **Send invitations**. Download rejected rows with **Download errors**.

## Limits and timing

One upload accepts 100 rows, but workspace limits remain 5, 25, or 50 active users by plan. An address receives at most 5 invitation emails per day. Valid roles are `admin`, `manager`, and `member`; `viewer` is Business-only.

## Troubleshooting

A duplicate email is imported once. A manager must already exist or appear earlier in the file. With **No seats available**, the invitation remains pending, but the person cannot enter until an administrator releases a seat.

> Pricing reference: Free is $0; Basic is $6 per user monthly or $60 annually; Pro is $10 monthly or $96 annually; Business is $16 monthly or $156 annually. Taxes are calculated separately.

After any change, refresh the page and verify the result in the named section. Permission changes apply immediately, while external integrations and reports can take their stated sync interval. Before a bulk action, download a control CSV and record the selected filters so you can compare the result without altering source entries.

If the problem continues, open **Help → Contact support**. Include the workspace ID, exact time with time zone, page name, and complete error text. Technical support responds within 3 business days; billing support responds within 2 business days. Never send a password, CVC, full card number, SAML response, or OAuth token.
