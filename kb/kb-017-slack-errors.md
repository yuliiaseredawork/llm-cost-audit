---
id: kb-017
title: Troubleshoot Slack Integration Errors
tags: [slack, errors, integrations]
---

# Troubleshoot Slack Integration Errors

Most Slack failures come from revoked authorization, an unlinked user account, or an integration disabled by an administrator. Time records remain stored.

## Steps

Check **Settings → Integrations → Slack**. For **Reconnect required**, click **Reconnect**, select the same workspace, and click **Allow**. Then run `/acme status` in a direct message to the application. A valid response confirms the connection.

## Limits and timing

Acme waits 10 seconds for Slack and retries a notification up to 3 times. Normal notification delay is 5 minutes. Commands are submitted once; clicking **Start timer** twice may return an error but cannot create two concurrent timers.

## Troubleshooting

For `not_allowed_token_type`, remove the Slack application and reconnect from Acme. For `channel_not_found`, select another channel and click **Save**. Give support the error code and timestamp, never the OAuth token.

> Pricing reference: Free is $0; Basic is $6 per user monthly or $60 annually; Pro is $10 monthly or $96 annually; Business is $16 monthly or $156 annually. Taxes are calculated separately.

After any change, refresh the page and verify the result in the named section. Permission changes apply immediately, while external integrations and reports can take their stated sync interval. Before a bulk action, download a control CSV and record the selected filters so you can compare the result without altering source entries.

If the problem continues, open **Help → Contact support**. Include the workspace ID, exact time with time zone, page name, and complete error text. Technical support responds within 3 business days; billing support responds within 2 business days. Never send a password, CVC, full card number, SAML response, or OAuth token.
