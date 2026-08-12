---
id: kb-025
title: Require SSO and Use Emergency Access
tags: [sso, access, security]
---

# Require SSO and Use Emergency Access

Business can require SSO for verified domains. Two emergency administrators retain password access so an identity-provider outage does not lock out the workspace.

## Steps

Under **Settings → Security → Single sign-on**, assign two active administrators in **Emergency access**. Enable **Require SSO**, enter the workspace name, and click **Confirm enablement**. Existing password sessions for normal users end within 15 minutes.

## Limits and timing

An SSO session lasts up to 12 hours and ends after 2 hours of inactivity. An emergency link is valid for 30 minutes. The workspace cannot remove or downgrade the last two emergency administrators while required SSO is active.

## Troubleshooting

During an identity-provider outage, an emergency administrator selects **Cannot sign in with SSO? → Emergency access**. After recovery, review **Settings → Security → Audit log**. Support will not disable SSO without verifying workspace ownership.

> Pricing reference: Free is $0; Basic is $6 per user monthly or $60 annually; Pro is $10 monthly or $96 annually; Business is $16 monthly or $156 annually. Taxes are calculated separately.

After any change, refresh the page and verify the result in the named section. Permission changes apply immediately, while external integrations and reports can take their stated sync interval. Before a bulk action, download a control CSV and record the selected filters so you can compare the result without altering source entries.

If the problem continues, open **Help → Contact support**. Include the workspace ID, exact time with time zone, page name, and complete error text. Technical support responds within 3 business days; billing support responds within 2 business days. Never send a password, CVC, full card number, SAML response, or OAuth token.
