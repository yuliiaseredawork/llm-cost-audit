---
id: kb-034
title: Troubleshoot the Mobile App
tags: [mobile, errors, sync]
---

# Troubleshoot the Mobile App

Sign-in failures, stuck timers, and queued syncs can usually be corrected without reinstalling. Protect unsynced entries before changing the application.

## Steps

Open **Profile → Sync**, check the queue, and tap **Sync now** on a stable network. For a stuck timer, choose **Today → Timer → Stop**. Close and reopen the app only after confirming the pending count.

## Limits and timing

Sync sends up to 500 entries per batch and retries automatically. Offline storage is limited to 10,000 entries or 30 days. Supported systems are iOS 16+ and Android 10+. System background limits may delay notifications by 15 minutes.

## Troubleshooting

Do not reinstall while the sync queue is nonzero; local records will be lost. For **Session expired**, sign in again and use the system browser for SSO. Give support the app version, OS version, and error code.

> Pricing reference: Free is $0; Basic is $6 per user monthly or $60 annually; Pro is $10 monthly or $96 annually; Business is $16 monthly or $156 annually. Taxes are calculated separately.

After any change, refresh the page and verify the result in the named section. Permission changes apply immediately, while external integrations and reports can take their stated sync interval. Before a bulk action, download a control CSV and record the selected filters so you can compare the result without altering source entries.

If the problem continues, open **Help → Contact support**. Include the workspace ID, exact time with time zone, page name, and complete error text. Technical support responds within 3 business days; billing support responds within 2 business days. Never send a password, CVC, full card number, SAML response, or OAuth token.
