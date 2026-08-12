---
id: kb-024
title: Configure SAML SSO
tags: [sso, saml, business]
---

# Configure SAML SSO

SAML 2.0 single sign-on is available only on Business. The Owner or an administrator with **Manage security** permission must configure it.

## Steps

Open **Settings → Security → Single sign-on**, copy **ACS URL** and **Entity ID** into the identity provider, then paste a metadata URL or upload XML up to 1 MB. Acme expects email in `NameID`. Click **Save**, then **Test connection**.

## Limits and timing

The SAML response must be signed and received within 5 minutes of issue. X.509 certificates must be unexpired. A workspace supports one identity provider configuration and up to 10 verified domains. Do not require SSO until the test succeeds.

## Troubleshooting

**Email attribute missing** means the provider did not send email in `NameID`. For **Certificate expired**, upload new metadata and retest. Existing SSO sessions can remain active for up to 12 hours.

> Pricing reference: Free is $0; Basic is $6 per user monthly or $60 annually; Pro is $10 monthly or $96 annually; Business is $16 monthly or $156 annually. Taxes are calculated separately.

After any change, refresh the page and verify the result in the named section. Permission changes apply immediately, while external integrations and reports can take their stated sync interval. Before a bulk action, download a control CSV and record the selected filters so you can compare the result without altering source entries.

If the problem continues, open **Help → Contact support**. Include the workspace ID, exact time with time zone, page name, and complete error text. Technical support responds within 3 business days; billing support responds within 2 business days. Never send a password, CVC, full card number, SAML response, or OAuth token.
