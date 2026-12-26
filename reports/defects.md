# AI-drafted defect summaries | Synthetic audit

## DEF01 · Duplicate capture · Critical

**Expected** — Accept only the earliest capture of each transaction ID.  
**Observed** — 20 exceptions including [246, 348, 368]. Review amount INR 95,570. A zero indicates no assigned estimate.  
**Reproduce** — Load the fixture and run R01 in validations.sql. Compare the rows against US01.  
**Proposed next step for Payments** — Compare gateway references before voiding an extra capture. Retest the matching positive and negative controls before closing. Root cause is unverified.

## DEF02 · Discount cap · High

**Expected** — Keep the applied discount at or below the approved 20 percent cap.  
**Observed** — 20 exceptions including [338, 544, 1286]. Review amount INR 10,220. A zero indicates no assigned estimate.  
**Reproduce** — Load the fixture and run R02 in validations.sql. Compare the rows against US02.  
**Proposed next step for Pricing** — Require a promotion approval at checkout. Retest the matching positive and negative controls before closing. Root cause is unverified.

## DEF03 · Negative discount · High

**Expected** — Apply a nonnegative discount.  
**Observed** — 20 exceptions including [176, 228, 728]. Review amount INR 1,000. A zero indicates no assigned estimate.  
**Reproduce** — Load the fixture and run R03 in validations.sql. Compare the rows against US03.  
**Proposed next step for Pricing** — Reject negative adjustments at entry. Retest the matching positive and negative controls before closing. Root cause is unverified.

## DEF04 · Quantity · High

**Expected** — Require a positive quantity.  
**Observed** — 20 exceptions including [106, 236, 422]. Review amount INR 0. A zero indicates no assigned estimate.  
**Reproduce** — Load the fixture and run R04 in validations.sql. Compare the rows against US04.  
**Proposed next step for Fulfilment** — Validate the basket before reserving stock. Retest the matching positive and negative controls before closing. Root cause is unverified.

## DEF05 · Unit price · High

**Expected** — Require a positive unit price.  
**Observed** — 20 exceptions including [132, 224, 284]. Review amount INR 0. A zero indicates no assigned estimate.  
**Reproduce** — Load the fixture and run R05 in validations.sql. Compare the rows against US05.  
**Proposed next step for Catalog** — Reject invalid prices on import. Retest the matching positive and negative controls before closing. Root cause is unverified.

## DEF06 · Missing customer · Medium

**Expected** — Record a customer key on every order.  
**Observed** — 20 exceptions including [408, 586, 846]. Review amount INR 0. A zero indicates no assigned estimate.  
**Reproduce** — Load the fixture and run R06 in validations.sql. Compare the rows against US06.  
**Proposed next step for Sales** — Require a buyer or guest key. Retest the matching positive and negative controls before closing. Root cause is unverified.

## DEF07 · Unknown customer · Medium

**Expected** — Match each populated buyer key to a registered customer.  
**Observed** — 20 exceptions including [466, 564, 628]. Review amount INR 0. A zero indicates no assigned estimate.  
**Reproduce** — Load the fixture and run R07 in validations.sql. Compare the rows against US07.  
**Proposed next step for Sales** — Check dimension refresh before replaying orphan orders. Retest the matching positive and negative controls before closing. Root cause is unverified.

## DEF08 · Delivery chronology · Medium

**Expected** — Deliver orders on or after the order date.  
**Observed** — 20 exceptions including [44, 494, 746]. Review amount INR 0. A zero indicates no assigned estimate.  
**Reproduce** — Load the fixture and run R08 in validations.sql. Compare the rows against US08.  
**Proposed next step for Fulfilment** — Reconcile carrier and checkout timestamps. Retest the matching positive and negative controls before closing. Root cause is unverified.

## DEF09 · Missing delivery date · Medium

**Expected** — Record the delivery date when status is Delivered.  
**Observed** — 20 exceptions including [378, 474, 492]. Review amount INR 0. A zero indicates no assigned estimate.  
**Reproduce** — Load the fixture and run R09 in validations.sql. Compare the rows against US09.  
**Proposed next step for Fulfilment** — Backfill verified carrier confirmations. Retest the matching positive and negative controls before closing. Root cause is unverified.

## DEF10 · Cancelled capture · Critical

**Expected** — Leave zero net captured amount after cancellation.  
**Observed** — 20 exceptions including [1396, 1438, 1462]. Review amount INR 105,525. A zero indicates no assigned estimate.  
**Reproduce** — Load the fixture and run R10 in validations.sql. Compare the rows against US10.  
**Proposed next step for Payments** — Reconcile the cancellation and refund queues. Retest the matching positive and negative controls before closing. Root cause is unverified.

## DEF11 · Excess refund · Critical

**Expected** — Limit cumulative refunds to captured funds.  
**Observed** — 20 exceptions including [86, 194, 386]. Review amount INR 2,000. A zero indicates no assigned estimate.  
**Reproduce** — Load the fixture and run R11 in validations.sql. Compare the rows against US11.  
**Proposed next step for Finance** — Lock the available balance during reimbursement. Retest the matching positive and negative controls before closing. Root cause is unverified.

## DEF12 · Negative refund · High

**Expected** — Record refunds as nonnegative amounts.  
**Observed** — 20 exceptions including [252, 444, 592]. Review amount INR 500. A zero indicates no assigned estimate.  
**Reproduce** — Load the fixture and run R12 in validations.sql. Compare the rows against US12.  
**Proposed next step for Finance** — Normalize refund signs before ledger ingestion. Retest the matching positive and negative controls before closing. Root cause is unverified.

## DEF13 · Line mismatch · High

**Expected** — Match gross value to valid quantity times unit price.  
**Observed** — 20 exceptions including [288, 376, 398]. Review amount INR 2,000. A zero indicates no assigned estimate.  
**Reproduce** — Load the fixture and run R13 in validations.sql. Compare the rows against US13.  
**Proposed next step for Finance** — Recalculate lines from the approved price snapshot. Retest the matching positive and negative controls before closing. Root cause is unverified.

## DEF14 · Payment mismatch · High

**Expected** — Capture the discounted invoice value on delivered orders.  
**Observed** — 20 exceptions including [344, 616, 1676]. Review amount INR 800. A zero indicates no assigned estimate.  
**Reproduce** — Load the fixture and run R14 in validations.sql. Compare the rows against US14.  
**Proposed next step for Finance** — Compare settlement totals with invoice balances. Retest the matching positive and negative controls before closing. Root cause is unverified.

## DEF15 · Currency · Medium

**Expected** — Use INR for all orders in this domestic ledger.  
**Observed** — 20 exceptions including [318, 496, 818]. Review amount INR 0. A zero indicates no assigned estimate.  
**Reproduce** — Load the fixture and run R15 in validations.sql. Compare the rows against US15.  
**Proposed next step for Treasury** — Route international orders to a separate ledger. Retest the matching positive and negative controls before closing. Root cause is unverified.
