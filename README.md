# Order Audit | Business requirements and data quality

[Open dashboard](https://vishwajeetsingh33.github.io/order-audit/) · [BRD and process flow](BRD.md) · [15 user stories](stories.md) · [30 executed tests](reports/test_cases.csv) · [SQL controls](validations.sql)

**Start with cancellations and duplicate captures.** Together they account for ₹2,01,095 of ₹2,17,615 in potential discrepancies in this synthetic ledger. Compare the payment gateway to the cancellation queue before approving any correction. These amounts combine potential customer overcharges and business undercollections.

| Synthetic orders | Seeded faults | Detected | False positives | Missed |
|---:|---:|---:|---:|---:|
| 5,000 | 300 | 300 | 0 | 0 |

## Explore the case

Choose Payments on the dashboard. Review the example order and type “prevent duplicate captures” into the drafting form. Compare the suggested query with R01 in [validations.sql](validations.sql). Follow the order ID into [the exception register](reports/exceptions.csv) and [defect reports](reports/defects.md).

The policy catalog maps each control to its owner, severity, acceptance example, SQL predicate and proposed response. Python compiles the catalog into stories, test expectations, SQL and defect summaries. The browser matches a requirement to the closest catalog entry using word prefixes. Confirm that match. New policies require analyst review.

## Reproduce with Python 3.12

Run these commands from the repository root. The first command regenerates the synthetic fixture and reports. No external packages are required.

```sh
python audit.py
python build.py
python llm.py "Prevent duplicate captures" --prompt
```

The detector reads orders and customer keys. It never reads the [seed manifest](data/seed.csv) while executing SQL. The scorer compares exact (order ID, rule ID) pairs afterward. Each rule has 20 injected cases and 30 regression checks cover the 15 positive and 15 negative controls. [Results](reports/score.json) apply only to controlled single-error records. The simulation and rules share design assumptions. Perfect fixture recall does not establish production accuracy.

## AI drafting

ChatGPT drafted the control catalog, story patterns, remediation proposals and [management review](reports/review.md). The default report assembly is deterministic. For a new requirement the optional Gemini client sends the requirement, schema, policy and synthetic rule totals to a configured model. Set GEMINI_API_KEY and GEMINI_MODEL privately and omit --prompt. Review the resulting criteria and SQL manually. The client cannot execute generated SQL. API use may incur fees. No credentials are required for local checks.
