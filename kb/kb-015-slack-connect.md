---
id: kb-015
title: Connect Slack
tags: [slack, integrations, setup]
---

# Connect Slack

Slack is available on Basic, Pro, and Business. One Acme workspace connects to one Slack workspace, and each user links one Slack account.

## Steps

An Acme administrator opens **Settings → Integrations → Slack**, clicks **Connect Slack**, selects a workspace, and clicks **Allow**. In Slack, open Acme Timesheets, click **Connect account**, and complete sign-in. Both applications should show **Connected**.

## Limits and timing

Installation requires Slack administrator approval and an Acme administrator role. Timer commands are processed immediately. Notifications normally arrive within 5 minutes. Disconnecting Slack removes the authorization but keeps all time entries already created.

## Troubleshooting

For **Workspace already connected**, disconnect the old Acme workspace first. If Slack hides the application, ask the Slack Owner to approve it in **Manage apps**. Reinstalling does not duplicate existing time entries.

> Pricing reference: Free is $0; Basic is $6 per user monthly or $60 annually; Pro is $10 monthly or $96 annually; Business is $16 monthly or $156 annually. Taxes are calculated separately.

After any change, refresh the page and verify the result in the named section. Permission changes apply immediately, while external integrations and reports can take their stated sync interval. Before a bulk action, download a control CSV and record the selected filters so you can compare the result without altering source entries.

If the problem continues, open **Help → Contact support**. Include the workspace ID, exact time with time zone, page name, and complete error text. Technical support responds within 3 business days; billing support responds within 2 business days. Never send a password, CVC, full card number, SAML response, or OAuth token.
