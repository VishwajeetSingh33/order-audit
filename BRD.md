# Business requirements document | Order reconciliation

**Version 1.0 · Portfolio simulation · Proposed for review by Finance, Payments and QA**

## Decision and scope

Finance needs a daily list of orders to reconcile before closing the domestic ledger. A transaction retry can appear twice, a coupon can exceed policy, and an order can stay charged after cancellation. Prioritize customer harm and review amount. No exception authorizes an automatic refund or a change to the source.

The scope covers one line per order, INR, integer rupees, a single transaction reference per capture and cumulative refunds. The lowest order ID represents the original capture. An order ID is unique, while a transaction ID may repeat. Non-INR values require review without currency conversion. Partial deliveries, split tenders, taxes and chargeback disputes require separate rules.

## Proposed operating process

```mermaid
flowchart TD
 A[Load orders and customer keys] --> B[Run 15 read-only checks]
 B --> C{Any flags?}
 C -->|No| D[Mark batch reviewed]
 C -->|Yes| E[Group by order and assign owner]
 E --> F[Reconcile gateway and invoice evidence]
 F --> G{Confirmed defect?}
 G -->|Yes| H[Approve correction upstream]
 H --> I[Retest corrected record]
 I --> B
 G -->|No| J[Document exception and reviewer]
 J --> D
```

## Requirements and ownership

| ID | Business requirement | Evidence and acceptance |
|---|---|---|
| BR1 | Payments identifies repeated captures and unreversed cancellations. | R01 and R10 flag only the later capture or positive remaining balance. |
| BR2 | Pricing enforces discounts from 0% through 20% inclusive. | R02 and R03 report only the excess or negative amount. |
| BR3 | Catalog, Sales and Fulfilment validate quantities, prices, buyer keys and dates. | R04–R09 distinguish missing and unknown keys and reject impossible timelines. |
| BR4 | Finance reconciles refunds and invoice totals. Treasury isolates foreign currency. | R11–R15 identify sign errors, excess payouts, differences and invalid currency. |
| BR5 | QA reproduces findings by order and rule. | Each story links to one rule and two executed cases. Require all 30 to pass and at least 95% precision and recall on the seed fixture. |
| BR6 | Finance reviews each order once. | Display the largest assigned discrepancy per order. Retain every rule hit in the exception log. |

## Controls and release

A production run would use a read-only snapshot after daily settlement. Reject duplicate order keys and quarantine malformed records before validation. Retain rule version, input batch, owner, review decision and evidence. Critical flags require Payments review before close. Only an authorized operator can correct the payment system. Validate against a second independent sample before deployment. These operating controls are proposals.

Review amounts measure gross discrepancies in either direction. Zero means no assigned estimate. Compare the flag register to the seed manifest only after detection. The current fixture uses exactly one error per affected row. QA should add overlapping violations and boundary tests before a production trial.

## Traceability

[Policy catalog](policy.psv) · [Stories and criteria](stories.md) · [SQL](validations.sql) · [Case results](reports/test_cases.csv) · [Exceptions](reports/exceptions.csv) · [Defect drafts](reports/defects.md)
