-- R01 Duplicate capture
SELECT id, 'R01' AS rule, paid AS exposure
FROM orders o WHERE EXISTS (SELECT 1 FROM orders b WHERE b.tx=o.tx AND b.id<o.id);

-- R02 Discount cap
SELECT id, 'R02' AS rule, discount-gross/5 AS exposure
FROM orders o WHERE discount>gross*0.2;

-- R03 Negative discount
SELECT id, 'R03' AS rule, -discount AS exposure
FROM orders o WHERE discount<0;

-- R04 Quantity
SELECT id, 'R04' AS rule, 0 AS exposure
FROM orders o WHERE qty<=0;

-- R05 Unit price
SELECT id, 'R05' AS rule, 0 AS exposure
FROM orders o WHERE price<=0;

-- R06 Missing customer
SELECT id, 'R06' AS rule, 0 AS exposure
FROM orders o WHERE customer IS NULL OR trim(customer)='';

-- R07 Unknown customer
SELECT id, 'R07' AS rule, 0 AS exposure
FROM orders o WHERE customer IS NOT NULL AND trim(customer)<>'' AND NOT EXISTS (SELECT 1 FROM customers c WHERE c.code=o.customer);

-- R08 Delivery chronology
SELECT id, 'R08' AS rule, 0 AS exposure
FROM orders o WHERE delivered<placed;

-- R09 Missing delivery date
SELECT id, 'R09' AS rule, 0 AS exposure
FROM orders o WHERE state='Delivered' AND delivered IS NULL;

-- R10 Cancelled capture
SELECT id, 'R10' AS rule, paid-refund AS exposure
FROM orders o WHERE state='Cancelled' AND paid>refund;

-- R11 Excess refund
SELECT id, 'R11' AS rule, refund-paid AS exposure
FROM orders o WHERE refund>paid;

-- R12 Negative refund
SELECT id, 'R12' AS rule, -refund AS exposure
FROM orders o WHERE refund<0;

-- R13 Line mismatch
SELECT id, 'R13' AS rule, abs(gross-qty*price) AS exposure
FROM orders o WHERE qty>0 AND price>0 AND gross<>qty*price;

-- R14 Payment mismatch
SELECT id, 'R14' AS rule, abs(paid-gross+discount) AS exposure
FROM orders o WHERE state='Delivered' AND paid<>gross-discount;

-- R15 Currency
SELECT id, 'R15' AS rule, 0 AS exposure
FROM orders o WHERE currency IS NULL OR currency<>'INR';