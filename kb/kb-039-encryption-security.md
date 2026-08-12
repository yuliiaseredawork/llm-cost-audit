---
id: kb-039
title: Encryption and Data Protection
tags: [security, encryption, data]
---

# Encryption and Data Protection

Acme protects network traffic with TLS 1.2 or later and encrypts workspace data and backups with AES-256. Access still depends on secure user accounts.

## Steps

Administrators review **Settings → Security → Sessions** and select **End session** for an unknown device. Business workspaces can inspect sign-ins and permission changes under **Security → Audit log**. Enable multifactor authentication in the connected SSO provider.

## Limits and timing

A password session can last 30 days. An SSO session lasts 12 hours and ends after 2 hours of inactivity. Business audit events remain for 365 days. Acme never displays a full payment-card number and never stores CVC.

## Troubleshooting

For suspected compromise, click **End all sessions**, change the password or revoke the identity-provider session, and record the event time. Send support the user ID and timestamp, never passwords, SAML responses, or tokens.

> Pricing reference: Free is $0; Basic is $6 per user monthly or $60 annually; Pro is $10 monthly or $96 annually; Business is $16 monthly or $156 annually. Taxes are calculated separately.

After any change, refresh the page and verify the result in the named section. Permission changes apply immediately, while external integrations and reports can take their stated sync interval. Before a bulk action, download a control CSV and record the selected filters so you can compare the result without altering source entries.

If the problem continues, open **Help → Contact support**. Include the workspace ID, exact time with time zone, page name, and complete error text. Technical support responds within 3 business days; billing support responds within 2 business days. Never send a password, CVC, full card number, SAML response, or OAuth token.
