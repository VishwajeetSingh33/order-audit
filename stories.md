# User stories and proposed acceptance criteria

## US01 · Duplicate capture
As a Payments analyst, I want to accept only the earliest capture of each transaction id so I can prevent double billing.

- Given a valid record, when R01 runs, then emit no exception for that row.
- Given a violation (reuse the previous transaction id), when R01 runs, then return the order ID, R01 and the review amount. Route to Payments without changing the ledger.

## US02 · Discount cap
As a Pricing analyst, I want to keep the applied discount at or below the approved 20 percent cap so I can protect margin.

- Given a valid record, when R02 runs, then emit no exception for that row.
- Given a violation (apply a 30 percent discount), when R02 runs, then return the order ID, R02 and the review amount. Route to Pricing without changing the ledger.

## US03 · Negative discount
As a Pricing analyst, I want to apply a nonnegative discount so I can avoid overcharging customers.

- Given a valid record, when R03 runs, then emit no exception for that row.
- Given a violation (set discount to minus 50), when R03 runs, then return the order ID, R03 and the review amount. Route to Pricing without changing the ledger.

## US04 · Quantity
As a Fulfilment analyst, I want to require a positive quantity so I can avoid empty shipments.

- Given a valid record, when R04 runs, then emit no exception for that row.
- Given a violation (set quantity to zero), when R04 runs, then return the order ID, R04 and the review amount. Route to Fulfilment without changing the ledger.

## US05 · Unit price
As a Catalog analyst, I want to require a positive unit price so I can avoid invalid catalogue values.

- Given a valid record, when R05 runs, then emit no exception for that row.
- Given a violation (set price to zero), when R05 runs, then return the order ID, R05 and the review amount. Route to Catalog without changing the ledger.

## US06 · Missing customer
As a Sales analyst, I want to record a customer key on every order so I can preserve traceability.

- Given a valid record, when R06 runs, then emit no exception for that row.
- Given a violation (clear the customer key), when R06 runs, then return the order ID, R06 and the review amount. Route to Sales without changing the ledger.

## US07 · Unknown customer
As a Sales analyst, I want to match each populated buyer key to a registered customer so I can link orders to valid accounts.

- Given a valid record, when R07 runs, then emit no exception for that row.
- Given a violation (use an unregistered buyer key), when R07 runs, then return the order ID, R07 and the review amount. Route to Sales without changing the ledger.

## US08 · Delivery chronology
As a Fulfilment analyst, I want to deliver orders on or after the order date so I can maintain trustworthy lead times.

- Given a valid record, when R08 runs, then emit no exception for that row.
- Given a violation (deliver one day before purchase), when R08 runs, then return the order ID, R08 and the review amount. Route to Fulfilment without changing the ledger.

## US09 · Missing delivery date
As a Fulfilment analyst, I want to record the delivery date when status is delivered so I can support delivery disputes.

- Given a valid record, when R09 runs, then emit no exception for that row.
- Given a violation (remove the date on a delivered order), when R09 runs, then return the order ID, R09 and the review amount. Route to Fulfilment without changing the ledger.

## US10 · Cancelled capture
As a Payments analyst, I want to leave zero net captured amount after cancellation so I can prevent retained customer funds.

- Given a valid record, when R10 runs, then emit no exception for that row.
- Given a violation (cancel a captured order without reversal), when R10 runs, then return the order ID, R10 and the review amount. Route to Payments without changing the ledger.

## US11 · Excess refund
As a Finance analyst, I want to limit cumulative refunds to captured funds so I can avoid excess payouts.

- Given a valid record, when R11 runs, then emit no exception for that row.
- Given a violation (refund 100 above payment), when R11 runs, then return the order ID, R11 and the review amount. Route to Finance without changing the ledger.

## US12 · Negative refund
As a Finance analyst, I want to record refunds as nonnegative amounts so I can keep settlement signs consistent.

- Given a valid record, when R12 runs, then emit no exception for that row.
- Given a violation (post a refund of minus 25), when R12 runs, then return the order ID, R12 and the review amount. Route to Finance without changing the ledger.

## US13 · Line mismatch
As a Finance analyst, I want to match gross value to valid quantity times unit price so I can reconcile the invoice.

- Given a valid record, when R13 runs, then emit no exception for that row.
- Given a violation (increase gross by 100 and adjust payment), when R13 runs, then return the order ID, R13 and the review amount. Route to Finance without changing the ledger.

## US14 · Payment mismatch
As a Finance analyst, I want to capture the discounted invoice value on delivered orders so I can identify short or excess collections.

- Given a valid record, when R14 runs, then emit no exception for that row.
- Given a violation (collect 40 less than due), when R14 runs, then return the order ID, R14 and the review amount. Route to Finance without changing the ledger.

## US15 · Currency
As a Treasury analyst, I want to use inr for all orders in this domestic ledger so I can avoid mixing currencies.

- Given a valid record, when R15 runs, then emit no exception for that row.
- Given a violation (submit a usd order), when R15 runs, then return the order ID, R15 and the review amount. Route to Treasury without changing the ledger.
