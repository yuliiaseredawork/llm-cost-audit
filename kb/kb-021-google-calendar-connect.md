---
id: kb-021
title: Connect Google Calendar
tags: [google calendar, integrations, calendar]
---

# Connect Google Calendar

Google Calendar is available on every plan. Acme reads events and suggests time entries but never changes the source calendar.

## Steps

Open **Profile → Integrations → Google Calendar**, click **Connect**, choose an account, and click **Allow**. Select the calendar, choose a default project, and click **Save**. Events appear under **Timesheet → Calendar** after the first sync.

## Limits and timing

Free supports one calendar per user; paid plans support 5. Acme imports events from 90 days in the past through 180 days in the future and refreshes every 15 minutes. Events longer than 24 hours or marked **Free** are ignored.

## Troubleshooting

If the calendar is empty, enable **Show calendar suggestions**. For **Access revoked**, click **Reconnect**. Removing a suggestion in Acme does not delete the Google event and does not prevent it from returning after the source event changes.

> Pricing reference: Free is $0; Basic is $6 per user monthly or $60 annually; Pro is $10 monthly or $96 annually; Business is $16 monthly or $156 annually. Taxes are calculated separately.

After any change, refresh the page and verify the result in the named section. Permission changes apply immediately, while external integrations and reports can take their stated sync interval. Before a bulk action, download a control CSV and record the selected filters so you can compare the result without altering source entries.

If the problem continues, open **Help → Contact support**. Include the workspace ID, exact time with time zone, page name, and complete error text. Technical support responds within 3 business days; billing support responds within 2 business days. Never send a password, CVC, full card number, SAML response, or OAuth token.
