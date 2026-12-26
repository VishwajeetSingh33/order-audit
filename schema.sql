CREATE TABLE customers(code TEXT PRIMARY KEY);
CREATE TABLE orders(id INTEGER PRIMARY KEY, tx TEXT, customer TEXT, placed TEXT, delivered TEXT, state TEXT, qty INTEGER, price INTEGER, gross INTEGER, discount INTEGER, paid INTEGER, refund INTEGER, currency TEXT);
