# Alder CRM product review

Public reference reviewed on 17 December 2026. This comparison covers the BottleCRM public site and documentation. It does not include access to its signed-in application or verification of its vendor claims.

| Reference | What visitors learn | Alder implementation | Remaining difference |
| --- | --- | --- | --- |
| [Homepage](https://bottlecrm.io/) | A sample pipeline shows stages, values and owners before signup. | Interactive sample records, editable statuses, live totals and a USD calculator. | Personal workspaces have no team owners or weighted forecasts. |
| [Features](https://bottlecrm.io/features) | Module pages explain a real task and its limitations. | Eight guides lead into workspace tools, including account and invoice tracking. | No hosted AI agents, native mobile deployment or bulk import. |
| [Industries](https://bottlecrm.io/industries) | Buyers can see a workflow suited to their industry. | Four practical guides for wholesale, consulting, creative work and software. | Guides do not automatically reconfigure a workspace. |
| [Pricing](https://bottlecrm.io/pricing) | Costs and hosting options are explained before conversion. | Monthly and annual workspace estimates, a feature comparison and billing details. | Only Starter is available. There is no paid checkout or claim of unlimited use. |
| [Docs](https://bottlecrm.io/docs) | Different paths serve users, administrators and integrators. | Interactive demo and first-day guide for the hosted edition. | No public API credentials or developer sign-up. |
| [Support](https://bottlecrm.io/contact) | Customers can describe the assistance they need. | Private account requests, a help page and a postal address. | Support submissions do not create email conversations or an SLA. |

## Workflow differences

- Sales uses list and stage views, with drag-and-drop and a keyboard-accessible status selector. Accounts and contacts suggest names in the editor. These are text references, not relational links.
- Today orders outstanding dated records by due date. It does not schedule notifications.
- Tickets are internal records. A seller can record updates in notes and use private articles for reusable answers. There is no customer-facing ticket portal.
- Receivables represent the sum of Sent invoice amounts. Partial payments, tax calculations, PDF generation and bank reconciliation are outside this version.
- Customer records use USD. Product subscriptions are presented in USD. Changing invoice status does not trigger a charge.

## Next decisions

Before offering team subscriptions, implement membership and permission policies and test isolation between organizations. Before enabling billing, finalize entitlements, customer support and refund terms, then test payment confirmation and cancellation against server-side subscription state.
