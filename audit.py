"""Controlled one-fault fixtures and an independent SQL runner."""

import csv, json, random, sqlite3
from pathlib import Path
from datetime import date, timedelta

rules = list(csv.DictReader(open("policy.psv"), delimiter="|"))


def write(name, rows):
    with open(name, "w", newline="", encoding="utf8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)


def fixtures():
    r = random.Random(418)
    rows = []
    truth = []
    for i in range(1, 5001):
        day = date(2026, 10, 1) + timedelta(days=r.randrange(60))
        qty = r.randint(1, 5)
        price = r.randint(3, 40) * 100
        gross = qty * price
        discount = gross * r.choice([0, 5, 10, 15, 20]) // 100
        paid = gross - discount
        row = dict(
            id=i,
            tx=f"T{i}",
            customer=f"C{r.randint(1,999)}",
            placed=str(day),
            delivered=str(day + timedelta(days=3)),
            state="Delivered",
            qty=qty,
            price=price,
            gross=gross,
            discount=discount,
            paid=paid,
            refund=0,
            currency="INR",
        )
        if i % 10 == 0:
            row.update(state="Cancelled", refund=paid, delivered=None)
        rows.append(row)
    ids = r.sample([i for i in range(2, 5001, 2) if i % 10], 300)
    for j, i in enumerate(ids):
        v = rows[i - 1]
        g = v["gross"]
        p = v["paid"]
        k = j % 15
        mutations = [
            dict(tx=rows[i - 2]["tx"]),
            dict(discount=g * 3 // 10, paid=g * 7 // 10),
            dict(discount=-50, paid=g + 50),
            dict(qty=0),
            dict(price=0),
            dict(customer=None),
            dict(customer="X"),
            dict(delivered=str(date.fromisoformat(v["placed"]) - timedelta(days=1))),
            dict(delivered=None),
            dict(state="Cancelled", delivered=None),
            dict(refund=p + 100),
            dict(refund=-25),
            dict(gross=g + 100, paid=p + 100),
            dict(paid=p - 40),
            dict(currency="USD"),
        ]
        v.update(mutations[k])
        truth.append(dict(id=i, rule=f"R{k+1:02}"))
    write("data/orders.csv", rows)
    write("data/seed.csv", truth)


def compile_sql():
    sql = []
    for n, r in enumerate(rules, 1):
        sql.append(f"""-- R{n:02} {r['name']}
SELECT id, 'R{n:02}' AS rule, {r['amount']} AS exposure
FROM orders o WHERE {r['predicate']};""")
    Path("validations.sql").write_text("\n\n".join(sql))
    return sql


def run(sql):
    db = sqlite3.connect(":memory:")
    db.executescript(Path("schema.sql").read_text())
    db.executemany(
        "INSERT INTO customers VALUES (?)", [(f"C{i}",) for i in range(1, 1000)]
    )
    with open("data/orders.csv") as f:
        reader = csv.reader(f)
        next(reader)
        db.executemany(
            "INSERT INTO orders VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?)",
            [[v or None for v in row] for row in reader],
        )
    db.row_factory = sqlite3.Row
    return [dict(x) for q in sql for x in db.execute(q)]


def report(hits):
    truth = {(int(x["id"]), x["rule"]) for x in csv.DictReader(open("data/seed.csv"))}
    found = {(x["id"], x["rule"]) for x in hits}
    write("reports/exceptions.csv", hits)
    stories = ["# User stories and proposed acceptance criteria\n"]
    tests = []
    defects = ["# AI-drafted defect summaries | Synthetic audit\n"]
    metrics = []
    for n, r in enumerate(rules, 1):
        code = f"R{n:02}"
        cases = [x for x in hits if x["rule"] == code]
        ids = [x["id"] for x in cases]
        amount = sum(x["exposure"] for x in cases)
        expected = [i for i, c in truth if c == code]
        metrics.append(
            dict(
                rule=code,
                name=r["name"],
                owner=r["owner"],
                severity=r["severity"],
                hits=len(ids),
                seeded=len(expected),
                correct=len(set(ids) & set(expected)),
                exposure=amount,
                example=ids[0] if ids else None,
                action=r["repair"],
                requirement=r["requirement"],
            )
        )
        stories.append(f"""## US{n:02} · {r['name']}
As a {r['owner']} analyst, I want to {r['requirement'].lower()} so I can {r['benefit']}.

- Given a valid record, when {code} runs, then emit no exception for that row.
- Given a violation ({r['example'].lower()}), when {code} runs, then return the order ID, {code} and the review amount. Route to {r['owner']} without changing the ledger.
""")
        for bad in [False, True]:
            i = expected[0] if bad else 1
            tests.append(
                dict(
                    test=f"TC{len(tests)+1:02}",
                    story=f"US{n:02}",
                    rule=code,
                    order=i,
                    setup=r["example"] if bad else "Use unchanged valid order 1",
                    expected="Flag" if bad else "Pass",
                    result="PASS" if ((i, code) in found) == bad else "FAIL",
                )
            )
        defects.append(f"""## DEF{n:02} · {r['name']} · {r['severity']}

**Expected** — {r['requirement']}.  
**Observed** — {len(ids)} exceptions including {ids[:3]}. Review amount INR {amount:,}. A zero indicates no assigned estimate.  
**Reproduce** — Load the fixture and run {code} in validations.sql. Compare the rows against US{n:02}.  
**Proposed next step for {r['owner']}** — {r['repair']}. Retest the matching positive and negative controls before closing. Root cause is unverified.
""")
    write("reports/test_cases.csv", tests)
    Path("stories.md").write_text("\n".join(stories), encoding="utf8")
    Path("reports/defects.md").write_text("\n".join(defects), encoding="utf8")
    Path("data/metrics.json").write_text(json.dumps(metrics, indent=2))
    totals = {}
    for x in hits:
        totals[x["id"]] = max(totals.get(x["id"], 0), x["exposure"])
    score = dict(
        true_positive=len(found & truth),
        false_positive=len(found - truth),
        missed=len(truth - found),
        precision=len(found & truth) / max(1, len(found)),
        recall=len(found & truth) / len(truth),
        review_inr=sum(totals.values()),
    )
    Path("reports/score.json").write_text(json.dumps(score, indent=2))
    print(score)
    assert (
        len(tests) == 30
        and all(t["result"] == "PASS" for t in tests)
        and len(truth) == 300
        and truth == found
    )


if __name__ == "__main__":
    fixtures()
    report(run(compile_sql()))
