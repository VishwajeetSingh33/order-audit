$("nav").innerHTML =
  option("owner", "Team", "All owners") +
  option("severity", "Priority", "All severities") +
  '<a href="https://github.com/VishwajeetSingh33/order-audit/blob/main/reports/defects.md">Defect summaries ↗</a>';
function draw() {
  let a = rows.filter(
      (x) =>
        (!$("#owner").value || x.owner == $("#owner").value) &&
        (!$("#severity").value || x.severity === $("#severity").value),
    ),
    s = (k) => sum(a, k);
  if (!a.length) {
    $("main").innerHTML =
      "<aside>No rules match these filters. Select another team or severity.</aside>";
    return;
  }
  a.sort((a, b) => b.exposure - a.exposure);
  let x = a[0];
  $("main").innerHTML =
    cards([
      ["Potential exposure", money(s("exposure"))],
      ["Flags", f(s("hits"))],
      ["Seeded recall", pc(s("correct"), s("seeded"))],
      ["False positives", s("hits") - s("correct")],
    ]) +
    '<div class="split">' +
    panel(
      "Review amounts by rule",
      bars(
        a.slice(0, 6).map((x) => [x.name, x.exposure]),
        money,
      ) +
        "<small>Up to six rules. Zero means no estimated monetary exposure.</small>",
    ) +
    panel(
      "First review · " + x.owner,
      "<h2>" +
        x.rule +
        " / " +
        x.name +
        "</h2><p>" +
        x.requirement +
        ".</p><aside>" +
        x.action +
        ". Example order <b>#" +
        x.example +
        "</b>.</aside><p>Each order in this fixture has at most one seeded error. Review amounts include overcharges, undercharges and refund discrepancies.</p>",
    ) +
    "</div>" +
    panel(
      "Control register",
      table(
        ["Rule", "Team", "Severity", "Seeded", "Detected", "Review amount"],
        a.map((x) => [
          x.rule + " · " + x.name,
          x.owner,
          x.severity,
          x.seeded,
          x.correct,
          money(x.exposure),
        ]),
      ),
    ) +
    "<br>" +
    panel(
      "Draft a requirement",
      '<p>Describe a control to retrieve a proposed story, acceptance test and SQL from the full policy catalog.</p><form><input aria-label="Requirement" placeholder="Prevent duplicate transactions"><button>Draft</button></form><div id="draft"></div>',
    );
  function draft(q) {
    let hits = rows
      .map((r) => [
        r,
        [...new Set(q.toLowerCase().match(/[a-z]+/g) || [])].filter(
          (w) =>
            w.length > 3 &&
            (r.name + " " + r.requirement + " " + r.action)
              .toLowerCase()
              .includes(w.slice(0, 5)),
        ).length,
      ])
      .sort((a, b) => b[1] - a[1]);
    let [r, n] = hits[0];
    $("#draft").innerHTML = n
      ? "<aside><b>Closest control · " +
        r.rule +
        "</b><p>As a " +
        r.owner +
        " analyst, I want to " +
        r.requirement.toLowerCase() +
        " so I can " +
        extra[r.rule].benefit +
        ".</p>Given order " +
        r.example +
        ", when this control runs, expect one " +
        r.rule +
        " exception. Order 1 should pass. Confirm the match before use.</aside><pre>" +
        extra[r.rule].sql.replaceAll("<", "&lt;") +
        "</pre>"
      : "<aside>No matching policy found.</aside>";
  }
  $("form").onsubmit = (e) => {
    e.preventDefault();
    draft($("input").value);
  };
  draft("duplicate transactions");
}
