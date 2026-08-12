---
id: kb-038
title: Time Zones and Sync Differences
tags: [time zones, sync, errors]
---

# Time Zones and Sync Differences

Acme stores timestamps in UTC and displays them in the user or report time zone. Changing a zone never changes the actual duration.

## Steps

Open **Profile → Local settings → Time zone**, select an IANA value such as **America/New_York**, and click **Save**. In reports, separately verify **Filters → Report time zone**. Refresh the page after changing either setting.

## Limits and timing

Google Calendar refreshes every 15 minutes, Jira every 10 minutes, and Slack notifications normally arrive within 5 minutes. During daylight-saving changes, duration uses the actual UTC timestamps even when a local hour repeats.

## Troubleshooting

If an entry appears on the adjacent day, compare profile and report zones. Check UTC under **Entry → Details** before editing duration. The mobile app uses the Acme profile zone, which may differ from the phone’s current zone.

> Pricing reference: Free is $0; Basic is $6 per user monthly or $60 annually; Pro is $10 monthly or $96 annually; Business is $16 monthly or $156 annually. Taxes are calculated separately.

After any change, refresh the page and verify the result in the named section. Permission changes apply immediately, while external integrations and reports can take their stated sync interval. Before a bulk action, download a control CSV and record the selected filters so you can compare the result without altering source entries.

If the problem continues, open **Help → Contact support**. Include the workspace ID, exact time with time zone, page name, and complete error text. Technical support responds within 3 business days; billing support responds within 2 business days. Never send a password, CVC, full card number, SAML response, or OAuth token.
