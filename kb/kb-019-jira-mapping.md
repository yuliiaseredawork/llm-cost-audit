---
id: kb-019
title: Map Jira Projects and Issues
tags: [jira, projects, issues]
---

# Map Jira Projects and Issues

Jira projects must be mapped to Acme projects before issue-based time entries can be created. Mapping determines where each entry appears in reports.

## Steps

Open **Settings → Integrations → Jira → Mapping**. For each Jira project, choose an existing Acme project or **Create project**, set the billing rate, and click **Save mapping**. Users can then search for an issue key such as `OPS-42` in the timer.

## Limits and timing

One Jira project maps to one Acme project. Each connection imports up to 100 projects and refreshes every 10 minutes. Closed issues remain searchable for 30 days but reject new timers unless **Allow closed issues** is enabled.

## Troubleshooting

If a key is missing, click **Sync now** and wait up to 10 minutes. **Project mapping missing** means the administrator did not save. Remapping affects future entries only; use **Timesheet → Bulk edit** for old records.

> Pricing reference: Free is $0; Basic is $6 per user monthly or $60 annually; Pro is $10 monthly or $96 annually; Business is $16 monthly or $156 annually. Taxes are calculated separately.

After any change, refresh the page and verify the result in the named section. Permission changes apply immediately, while external integrations and reports can take their stated sync interval. Before a bulk action, download a control CSV and record the selected filters so you can compare the result without altering source entries.

If the problem continues, open **Help → Contact support**. Include the workspace ID, exact time with time zone, page name, and complete error text. Technical support responds within 3 business days; billing support responds within 2 business days. Never send a password, CVC, full card number, SAML response, or OAuth token.
