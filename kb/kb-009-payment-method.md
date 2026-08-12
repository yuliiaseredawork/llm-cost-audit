---
id: kb-009
title: Add or Replace a Payment Method
tags: [billing, card, payment]
---

# Add or Replace a Payment Method

Paid subscriptions accept credit and debit cards that can process US-dollar online transactions. A workspace can have one primary payment method.

## Steps

Open **Settings → Billing → Payment method**, click **Add card** or **Replace card**, enter the cardholder name, number, expiration date, CVC, and billing address, then click **Save card**. Acme displays only the card brand and last 4 digits.

## Limits and timing

The bank may place a temporary authorization of up to $1, which normally disappears within 7 days. If bank verification opens, complete it within 10 minutes. Acme does not store the full card number or CVC.

## Troubleshooting

For **Card declined**, check the billing address, available limit, and permission for international online payments. After replacing a failed card, click **Retry payment now**. You cannot remove the only card while an active paid subscription still renews.

> Pricing reference: Free is $0; Basic is $6 per user monthly or $60 annually; Pro is $10 monthly or $96 annually; Business is $16 monthly or $156 annually. Taxes are calculated separately.

After any change, refresh the page and verify the result in the named section. Permission changes apply immediately, while external integrations and reports can take their stated sync interval. Before a bulk action, download a control CSV and record the selected filters so you can compare the result without altering source entries.

If the problem continues, open **Help → Contact support**. Include the workspace ID, exact time with time zone, page name, and complete error text. Technical support responds within 3 business days; billing support responds within 2 business days. Never send a password, CVC, full card number, SAML response, or OAuth token.
