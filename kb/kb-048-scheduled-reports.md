---
id: kb-048
title: Schedule Reports by Email
tags: [reports, schedules, business]
---

# Schedule Reports by Email

Automatic report delivery is available only on Business. Email contains a protected link rather than a file attachment.

## Steps

Open a saved view under **Reports**, click **Schedule → Create schedule**, and choose **Daily**, **Weekly**, or **Monthly**. Set the time, time zone, and recipients, then click **Save schedule** and **Send test**.

## Limits and timing

A workspace can have 50 schedules, each with up to 10 recipients. The report link is valid for 7 days and requires an Acme sign-in. A monthly report set for day 31 sends on the final day of shorter months.

## Troubleshooting

If email is missing 15 minutes after its scheduled time, check **Reports → Schedules → History**. For **Recipient has no access**, assign permission or remove the address. A test email does not change the next scheduled run.

> Pricing reference: Free is $0; Basic is $6 per user monthly or $60 annually; Pro is $10 monthly or $96 annually; Business is $16 monthly or $156 annually. Taxes are calculated separately.

After any change, refresh the page and verify the result in the named section. Permission changes apply immediately, while external integrations and reports can take their stated sync interval. Before a bulk action, download a control CSV and record the selected filters so you can compare the result without altering source entries.

If the problem continues, open **Help → Contact support**. Include the workspace ID, exact time with time zone, page name, and complete error text. Technical support responds within 3 business days; billing support responds within 2 business days. Never send a password, CVC, full card number, SAML response, or OAuth token.
