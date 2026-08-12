---
id: kb-018
title: Connect Jira Cloud
tags: [jira, integrations, pro]
---

# Connect Jira Cloud

Jira integration is available on Pro and Business. Acme supports Jira Cloud only; Jira Server and Jira Data Center are not supported.

## Steps

Open **Settings → Integrations → Jira**, click **Connect Jira Cloud**, choose the site, and select **Accept**. Under **Choose projects**, select up to 100 projects and click **Start sync**. The first import normally finishes within 15 minutes.

## Limits and timing

Later updates run every 10 minutes. One Jira site can connect to one Acme workspace, and one Acme workspace can use one Jira site. Acme imports the issue key, summary, status, and assignee, but not comments or attachments.

## Troubleshooting

For **Site already connected**, disconnect the previous workspace or choose another site. If a project is missing, grant Browse Projects permission in Jira. **Sync now** can be used only once every 10 minutes.

> Pricing reference: Free is $0; Basic is $6 per user monthly or $60 annually; Pro is $10 monthly or $96 annually; Business is $16 monthly or $156 annually. Taxes are calculated separately.

After any change, refresh the page and verify the result in the named section. Permission changes apply immediately, while external integrations and reports can take their stated sync interval. Before a bulk action, download a control CSV and record the selected filters so you can compare the result without altering source entries.

If the problem continues, open **Help → Contact support**. Include the workspace ID, exact time with time zone, page name, and complete error text. Technical support responds within 3 business days; billing support responds within 2 business days. Never send a password, CVC, full card number, SAML response, or OAuth token.
