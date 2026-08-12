---
id: kb-042
title: Audit Log and Active Sessions
tags: [audit, sessions, business]
---

# Audit Log and Active Sessions

Active-session management is available on every plan. The detailed audit log is Business-only and records sign-ins, role changes, SSO, exports, and billing actions.

## Steps

Open **Settings → Security → Sessions** to end one session or select **End all other sessions**. On Business, open **Security → Audit log**, set a date range and event filter, then click **Apply** or **Export CSV**.

## Limits and timing

Audit events are kept for 365 days. The screen displays 10,000 events and CSV exports up to 100,000. Password sessions can last 30 days; SSO sessions last 12 hours with a 2-hour idle timeout. Session termination completes within 5 minutes.

## Troubleshooting

If an event is missing, clear the user filter and check the report time zone. Events older than 365 days cannot be restored. During suspicious activity, end sessions first, then send support the event ID rather than personal data.

> Pricing reference: Free is $0; Basic is $6 per user monthly or $60 annually; Pro is $10 monthly or $96 annually; Business is $16 monthly or $156 annually. Taxes are calculated separately.

After any change, refresh the page and verify the result in the named section. Permission changes apply immediately, while external integrations and reports can take their stated sync interval. Before a bulk action, download a control CSV and record the selected filters so you can compare the result without altering source entries.

If the problem continues, open **Help → Contact support**. Include the workspace ID, exact time with time zone, page name, and complete error text. Technical support responds within 3 business days; billing support responds within 2 business days. Never send a password, CVC, full card number, SAML response, or OAuth token.
