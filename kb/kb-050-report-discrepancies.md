---
id: kb-050
title: Resolve Report Total Differences
tags: [reports, errors, verification]
---

# Resolve Report Total Differences

Different totals usually come from time zones, hidden filters, approval status, display rounding, archived projects, or the 5-minute calculation delay.

## Steps

Click **Clear all**, select the same date range and time zone, then choose **Refresh data**. Compare **Group by → Entries** with the total. For an independent check, create a CSV and compare `entry_id`, start time, and duration.

## Limits and timing

A report covers 366 days and displays 10,000 rows. Paid CSV supports 100,000 rows. The interface rounds displayed decimals to 2 places, while totals use original minutes. Wait 5 minutes after editing entries.

## Troubleshooting

Check **Approved only** and **Show archived**. If the difference remains, send support the saved-view ID, date range, time zone, and 3 example `entry_id` values. Do not send the full export when it contains personal data.

> Pricing reference: Free is $0; Basic is $6 per user monthly or $60 annually; Pro is $10 monthly or $96 annually; Business is $16 monthly or $156 annually. Taxes are calculated separately.

After any change, refresh the page and verify the result in the named section. Permission changes apply immediately, while external integrations and reports can take their stated sync interval. Before a bulk action, download a control CSV and record the selected filters so you can compare the result without altering source entries.

If the problem continues, open **Help → Contact support**. Include the workspace ID, exact time with time zone, page name, and complete error text. Technical support responds within 3 business days; billing support responds within 2 business days. Never send a password, CVC, full card number, SAML response, or OAuth token.
