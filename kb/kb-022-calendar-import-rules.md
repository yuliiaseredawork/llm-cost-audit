---
id: kb-022
title: Calendar Event Import Rules
tags: [google calendar, imports, time entries]
---

# Calendar Event Import Rules

Imported calendar events begin as suggestions. They do not count as tracked time until a user reviews and confirms them.

## Steps

Under **Timesheet → Calendar**, select an event, choose a project and task, correct the duration, and click **Add entry**. For recurring meetings, enable **Apply rule to future events**. Edit rules under **Profile → Integrations → Google Calendar → Rules**.

## Limits and timing

The import window is 90 days backward and 180 days forward, with a 15-minute refresh. An entry must last from 1 minute to 24 hours. Overlapping suggestions are allowed, but Acme warns before saving overlapping time.

## Troubleshooting

Events marked **Free**, longer than 24 hours, or missing a start time are skipped. If a meeting moves after confirmation, the saved entry does not change automatically. Open **Timesheet → Day → Edit** to correct it.

> Pricing reference: Free is $0; Basic is $6 per user monthly or $60 annually; Pro is $10 monthly or $96 annually; Business is $16 monthly or $156 annually. Taxes are calculated separately.

After any change, refresh the page and verify the result in the named section. Permission changes apply immediately, while external integrations and reports can take their stated sync interval. Before a bulk action, download a control CSV and record the selected filters so you can compare the result without altering source entries.

If the problem continues, open **Help → Contact support**. Include the workspace ID, exact time with time zone, page name, and complete error text. Technical support responds within 3 business days; billing support responds within 2 business days. Never send a password, CVC, full card number, SAML response, or OAuth token.
