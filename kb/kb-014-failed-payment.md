---
id: kb-014
title: Failed Renewal Payments
tags: [billing, payment, errors]
---

# Failed Renewal Payments

After a failed renewal, Acme automatically retries after 1, 3, and 7 days. The Owner and invoice recipients receive an email after each attempt.

## Steps

Open **Settings → Billing → Payment method**, click **Replace card**, save the new information, and select **Retry payment now**. A successful charge changes the invoice to **Paid** and restores editing immediately. Keep using the existing workspace.

## Limits and timing

On day 8 after the first failure, the workspace becomes read-only: timers stop, and new entries or exports are blocked. After 30 unpaid days, the subscription is canceled and the workspace moves to Free. Stored records are not deleted.

## Troubleshooting

For **Bank verification required**, complete the bank window within 10 minutes. For **Card declined**, ask the issuer to allow the US-dollar online transaction. Support cannot force a bank to accept the charge.

> Pricing reference: Free is $0; Basic is $6 per user monthly or $60 annually; Pro is $10 monthly or $96 annually; Business is $16 monthly or $156 annually. Taxes are calculated separately.

After any change, refresh the page and verify the result in the named section. Permission changes apply immediately, while external integrations and reports can take their stated sync interval. Before a bulk action, download a control CSV and record the selected filters so you can compare the result without altering source entries.

If the problem continues, open **Help → Contact support**. Include the workspace ID, exact time with time zone, page name, and complete error text. Technical support responds within 3 business days; billing support responds within 2 business days. Never send a password, CVC, full card number, SAML response, or OAuth token.
