---
id: kb-023
title: Troubleshoot Google Calendar
tags: [google calendar, errors, sync]
---

# Troubleshoot Google Calendar

A delay of up to 15 minutes is expected. For longer delays, verify authorization, the selected calendar, and the active import window.

## Steps

Open **Profile → Integrations → Google Calendar** and check **Last sync**. Click **Sync now**, wait 15 minutes, and refresh **Timesheet → Calendar**. For **Access revoked**, select **Reconnect** and approve the same Google account.

## Limits and timing

Manual sync is available once every 15 minutes. Free shows one calendar and paid plans show up to 5. Events outside 90 days in the past or 180 days in the future are intentionally excluded.

## Troubleshooting

A 429 error clears after an automatic retry. For repeated **Calendar not found**, remove the calendar and add it again. Give support the account email, calendar name, and timestamp, but never the Google password.

> Pricing reference: Free is $0; Basic is $6 per user monthly or $60 annually; Pro is $10 monthly or $96 annually; Business is $16 monthly or $156 annually. Taxes are calculated separately.

After any change, refresh the page and verify the result in the named section. Permission changes apply immediately, while external integrations and reports can take their stated sync interval. Before a bulk action, download a control CSV and record the selected filters so you can compare the result without altering source entries.

If the problem continues, open **Help → Contact support**. Include the workspace ID, exact time with time zone, page name, and complete error text. Technical support responds within 3 business days; billing support responds within 2 business days. Never send a password, CVC, full card number, SAML response, or OAuth token.
