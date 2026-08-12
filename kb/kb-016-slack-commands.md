---
id: kb-016
title: Slack Commands and Notifications
tags: [slack, timer, notifications]
---

# Slack Commands and Notifications

A linked user can manage only their own timer from Slack and receive reminders about missing time. Slack messages do not replace Acme records.

## Steps

Enter `/acme start`, select a project and task, and click **Start timer**. Use `/acme stop` to stop it and `/acme status` to view the current project and duration. Configure reminders under **Settings → Integrations → Slack → Notifications**.

## Limits and timing

A description is limited to 500 characters. Each user can run one timer. Reminders can be scheduled on weekdays from 08:00 to 20:00 in the user’s profile time zone and normally arrive within 5 minutes.

## Troubleshooting

For **Link your account**, click **Connect account**. For **Timer already running**, use `/acme status`, then `/acme stop`. If a reminder arrives at the wrong time, correct **Profile → Time zone** and wait for the next scheduled day.

> Pricing reference: Free is $0; Basic is $6 per user monthly or $60 annually; Pro is $10 monthly or $96 annually; Business is $16 monthly or $156 annually. Taxes are calculated separately.

After any change, refresh the page and verify the result in the named section. Permission changes apply immediately, while external integrations and reports can take their stated sync interval. Before a bulk action, download a control CSV and record the selected filters so you can compare the result without altering source entries.

If the problem continues, open **Help → Contact support**. Include the workspace ID, exact time with time zone, page name, and complete error text. Technical support responds within 3 business days; billing support responds within 2 business days. Never send a password, CVC, full card number, SAML response, or OAuth token.
