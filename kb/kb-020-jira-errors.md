---
id: kb-020
title: Troubleshoot Jira Sync Errors
tags: [jira, errors, sync]
---

# Troubleshoot Jira Sync Errors

The Jira status page shows the last successful sync, imported issue count, and latest error code. Existing records remain available during an outage.

## Steps

Open **Settings → Integrations → Jira → Status**. For **Authorization expired**, click **Reconnect**. For **Project access denied**, correct Browse Projects permission in Jira and click **Sync now**. Check the result after 10 minutes.

## Limits and timing

Acme imports up to 100 Jira projects. A cycle may take 15 minutes, and manual sync is limited to once per 10 minutes. During an error, imported issue names and statuses may be stale, but time entries are not removed.

## Troubleshooting

Do not delete the integration for a temporary 429 response; Acme retries automatically. If the error continues for 60 minutes, send support the workspace ID, Jira site URL, code, and timestamp. Never send OAuth tokens.

> Pricing reference: Free is $0; Basic is $6 per user monthly or $60 annually; Pro is $10 monthly or $96 annually; Business is $16 monthly or $156 annually. Taxes are calculated separately.

After any change, refresh the page and verify the result in the named section. Permission changes apply immediately, while external integrations and reports can take their stated sync interval. Before a bulk action, download a control CSV and record the selected filters so you can compare the result without altering source entries.

If the problem continues, open **Help → Contact support**. Include the workspace ID, exact time with time zone, page name, and complete error text. Technical support responds within 3 business days; billing support responds within 2 business days. Never send a password, CVC, full card number, SAML response, or OAuth token.
