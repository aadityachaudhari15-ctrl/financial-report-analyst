"""Build a self-contained interactive HTML dashboard from cleaned financial CSVs."""

import json
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
CLEAN_CSV = ROOT / "data" / "cleaned" / "financial_clean.csv"
RATIOS_CSV = ROOT / "data" / "cleaned" / "ratios.csv"
OUT_HTML = ROOT / "dashboard" / "index.html"

# Configure these when reusing the dashboard for another company/report
COMPANY_NAME = "Infosys Ltd"
STATEMENT_TYPE = "Standalone P&L"
SOURCE_LABEL = "Infosys Integrated Annual Report 2025-26"
UNIT_LABEL = "Rs crore"


def build_dashboard():
    fin = pd.read_csv(CLEAN_CSV)
    ratios = pd.read_csv(RATIOS_CSV)

    prev_col, curr_col = fin.columns[1], fin.columns[2]
    fin["Change"] = fin[curr_col] - fin[prev_col]
    fin["Growth_%"] = fin.apply(
        lambda r: round((r[curr_col] - r[prev_col]) / r[prev_col] * 100, 2)
        if pd.notna(r[prev_col]) and r[prev_col] != 0
        else None,
        axis=1,
    )

    records = fin.where(pd.notna(fin), None).to_dict(orient="records")
    ratio_records = ratios.where(pd.notna(ratios), None).to_dict(orient="records")

    payload = json.dumps(
        {
            "company": COMPANY_NAME,
            "statementType": STATEMENT_TYPE,
            "source": SOURCE_LABEL,
            "unit": UNIT_LABEL,
            "prevYear": prev_col,
            "currYear": curr_col,
            "metrics": records,
            "ratios": ratio_records,
        }
    )

    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Financial Report Analyst — {COMPANY_NAME} ({prev_col} vs {curr_col})</title>
  <style>
    :root {{
      --bg: #0f172a;
      --surface: #1e293b;
      --surface-alt: #273549;
      --border: #334155;
      --text: #f1f5f9;
      --muted: #94a3b8;
      --blue: #38bdf8;
      --blue-dark: #0284c7;
      --green: #34d399;
      --orange: #fb923c;
      --red: #f87171;
    }}
    * {{ box-sizing: border-box; margin: 0; padding: 0; }}
    body {{
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
      background: var(--bg);
      color: var(--text);
      line-height: 1.5;
      padding: 24px;
    }}
    .container {{ max-width: 1160px; margin: 0 auto; }}
    header {{
      display: flex;
      flex-wrap: wrap;
      justify-content: space-between;
      align-items: center;
      gap: 12px;
      margin-bottom: 24px;
      padding-bottom: 16px;
      border-bottom: 1px solid var(--border);
    }}
    h1 {{ font-size: 1.5rem; font-weight: 700; }}
    .subtitle {{ color: var(--muted); font-size: 0.9rem; margin-top: 2px; }}
    .badge {{
      background: var(--surface);
      border: 1px solid var(--border);
      padding: 6px 12px;
      border-radius: 999px;
      font-size: 0.82rem;
      color: var(--blue);
    }}
    .kpi-grid {{
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
      gap: 16px;
      margin-bottom: 24px;
    }}
    .kpi-card {{
      background: var(--surface);
      border: 1px solid var(--border);
      border-radius: 12px;
      padding: 18px;
    }}
    .kpi-label {{ font-size: 0.82rem; color: var(--muted); text-transform: uppercase; letter-spacing: 0.04em; }}
    .kpi-value {{ font-size: 1.65rem; font-weight: 700; margin: 6px 0 4px; }}
    .kpi-sub {{ font-size: 0.85rem; color: var(--muted); }}
    .pos {{ color: var(--green); font-weight: 600; }}
    .neg {{ color: var(--red); font-weight: 600; }}
    .warn {{ color: var(--orange); font-weight: 600; }}
    .tabs {{
      display: flex;
      gap: 8px;
      margin-bottom: 18px;
      flex-wrap: wrap;
    }}
    .tab-btn {{
      background: var(--surface);
      color: var(--muted);
      border: 1px solid var(--border);
      padding: 8px 16px;
      border-radius: 8px;
      cursor: pointer;
      font-size: 0.9rem;
      font-weight: 500;
    }}
    .tab-btn.active {{
      background: var(--blue-dark);
      color: #fff;
      border-color: var(--blue);
    }}
    .panel {{ display: none; }}
    .panel.active {{ display: block; }}
    .grid-2 {{
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(340px, 1fr));
      gap: 18px;
    }}
    .card {{
      background: var(--surface);
      border: 1px solid var(--border);
      border-radius: 12px;
      padding: 20px;
      margin-bottom: 18px;
    }}
    .card h2 {{ font-size: 1.05rem; margin-bottom: 14px; }}
    .bar-row {{ margin-bottom: 14px; }}
    .bar-head {{
      display: flex;
      justify-content: space-between;
      font-size: 0.86rem;
      margin-bottom: 5px;
    }}
    .bar-track {{
      background: var(--bg);
      border-radius: 6px;
      height: 12px;
      overflow: hidden;
      margin-bottom: 4px;
    }}
    .bar-fill {{ height: 100%; border-radius: 6px; transition: width 0.3s ease; }}
    .legend {{
      display: flex;
      gap: 16px;
      font-size: 0.82rem;
      color: var(--muted);
      margin-bottom: 12px;
    }}
    .dot {{
      display: inline-block;
      width: 10px;
      height: 10px;
      border-radius: 50%;
      margin-right: 5px;
    }}
    .controls {{
      display: flex;
      justify-content: space-between;
      align-items: center;
      gap: 12px;
      margin-bottom: 12px;
      flex-wrap: wrap;
    }}
    input[type="search"] {{
      background: var(--bg);
      border: 1px solid var(--border);
      color: var(--text);
      padding: 8px 12px;
      border-radius: 8px;
      width: 260px;
      font-size: 0.9rem;
    }}
    table {{ width: 100%; border-collapse: collapse; font-size: 0.9rem; }}
    th, td {{
      padding: 10px 12px;
      border-bottom: 1px solid var(--border);
      text-align: right;
    }}
    th:first-child, td:first-child {{ text-align: left; }}
    th {{ color: var(--muted); font-weight: 600; font-size: 0.82rem; text-transform: uppercase; }}
    tr:hover td {{ background: var(--surface-alt); }}
    footer {{
      margin-top: 20px;
      font-size: 0.82rem;
      color: var(--muted);
      text-align: center;
    }}
  </style>
</head>
<body>
  <div class="container">
    <header>
      <div>
        <h1>{COMPANY_NAME} — {STATEMENT_TYPE} Dashboard</h1>
        <div class="subtitle">Integrated Annual Report ({prev_col} vs {curr_col}) &bull; Automated Python Pipeline</div>
      </div>
      <div class="badge">All amounts in {UNIT_LABEL}</div>
    </header>

    <section class="kpi-grid" id="kpiGrid"></section>

    <div class="tabs">
      <button class="tab-btn active" data-tab="overview">Overview &amp; Ratios</button>
      <button class="tab-btn" data-tab="expenses">Expense Breakdown</button>
      <button class="tab-btn" data-tab="table">Full P&amp;L Table</button>
    </div>

    <section id="overview" class="panel active">
      <div class="grid-2">
        <div class="card">
          <h2>Income &amp; Profitability ({curr_col} vs {prev_col})</h2>
          <div class="legend">
            <span><span class="dot" style="background: var(--muted);"></span>{prev_col}</span>
            <span><span class="dot" style="background: var(--blue);"></span>{curr_col}</span>
          </div>
          <div id="headlineBars"></div>
        </div>
        <div class="card">
          <h2>Margins &amp; Efficiency Ratios (%)</h2>
          <div class="legend">
            <span><span class="dot" style="background: var(--muted);"></span>{prev_col}</span>
            <span><span class="dot" style="background: var(--green);"></span>{curr_col}</span>
          </div>
          <div id="ratioBars"></div>
        </div>
      </div>
      <div class="card">
        <h2>Key Observations</h2>
        <ul id="keyObservations" style="padding-left: 18px; color: var(--muted); font-size: 0.92rem;"></ul>
      </div>
    </section>

    <section id="expenses" class="panel">
      <div class="card">
        <h2>Expense Categories ({curr_col} vs {prev_col})</h2>
        <div class="legend">
          <span><span class="dot" style="background: var(--muted);"></span>{prev_col}</span>
          <span><span class="dot" style="background: var(--orange);"></span>{curr_col}</span>
        </div>
        <div id="expenseBars"></div>
      </div>
    </section>

    <section id="table" class="panel">
      <div class="card">
        <div class="controls">
          <h2 style="margin: 0;">Complete Standalone Statement of Profit &amp; Loss</h2>
          <input type="search" id="searchBox" placeholder="Filter line items..." />
        </div>
        <div style="overflow-x: auto;">
          <table>
            <thead>
              <tr>
                <th>Particulars</th>
                <th>{prev_col}</th>
                <th>{curr_col}</th>
                <th>Change</th>
                <th>YoY Growth</th>
              </tr>
            </thead>
            <tbody id="plBody"></tbody>
          </table>
        </div>
      </div>
    </section>

    <footer>Educational project &bull; Data source: {SOURCE_LABEL} &bull; Not investment advice.</footer>
  </div>

  <script>
    const DATA = {payload};
    const prevKey = DATA.prevYear;
    const currKey = DATA.currYear;

    const fmt = (n) => n === null || n === undefined ? "—" : Number(n).toLocaleString("en-IN", {{ maximumFractionDigits: 2 }});
    const byName = (name) => DATA.metrics.find((m) => m.Metric === name);

    // KPI Cards
    const kpiNames = [
      "Revenue from Operations",
      "Total Expenses",
      "Profit Before Tax",
      "Net Profit"
    ];
    const kpiGrid = document.getElementById("kpiGrid");
    kpiNames.forEach((name) => {{
      const m = byName(name);
      if (!m) return;
      const isExpense = name === "Total Expenses";
      const cls = isExpense
        ? (m["Growth_%"] > 0 ? "warn" : "pos")
        : (m["Growth_%"] >= 0 ? "pos" : "neg");
      const sign = m["Growth_%"] >= 0 ? "+" : "";
      kpiGrid.innerHTML += `
        <div class="kpi-card">
          <div class="kpi-label">${{m.Metric}}</div>
          <div class="kpi-value">&#8377;${{fmt(m[currKey])}} Cr</div>
          <div class="kpi-sub">
            <span class="${{cls}}">${{sign}}${{m["Growth_%"].toFixed(2)}}%</span>
            vs &#8377;${{fmt(m[prevKey])}} Cr (${{prevKey}})
          </div>
        </div>
      `;
    }});

    // Helper to render dual horizontal bars
    function renderDualBars(containerId, items, colorCurr, isPct = false) {{
      const el = document.getElementById(containerId);
      const maxVal = Math.max(...items.flatMap((x) => [x.prev, x.curr]), 1);
      el.innerHTML = items.map((item) => {{
        const wPrev = Math.max(0, (item.prev / maxVal) * 100);
        const wCurr = Math.max(0, (item.curr / maxVal) * 100);
        const unit = isPct ? "%" : " Cr";
        return `
          <div class="bar-row">
            <div class="bar-head">
              <span>${{item.label}}</span>
              <span>${{fmt(item.prev)}}${{unit}} &rarr; <strong>${{fmt(item.curr)}}${{unit}}</strong></span>
            </div>
            <div class="bar-track"><div class="bar-fill" style="width:${{wPrev}}%; background: var(--muted);"></div></div>
            <div class="bar-track"><div class="bar-fill" style="width:${{wCurr}}%; background: ${{colorCurr}};"></div></div>
          </div>
        `;
      }}).join("");
    }}

    // Overview bars
    const headlineNames = [
      "Revenue from Operations",
      "Total Income",
      "Total Expenses",
      "Profit Before Tax",
      "Net Profit"
    ];
    renderDualBars(
      "headlineBars",
      headlineNames.map((n) => ({{ label: n, prev: byName(n)[prevKey], curr: byName(n)[currKey] }})),
      "var(--blue)"
    );

    const rPrev = DATA.ratios[0];
    const rCurr = DATA.ratios[1];
    const ratioKeys = ["Net Profit Margin %", "PBT Margin %", "Expense Ratio %", "Effective Tax Rate %"];
    renderDualBars(
      "ratioBars",
      ratioKeys.map((k) => ({{ label: k, prev: rPrev[k], curr: rCurr[k] }})),
      "var(--green)",
      true
    );

    // Expense breakdown bars
    const expenseNames = [
      "Employee Benefit Expenses",
      "Cost of Technical Sub-contractors",
      "Cost of Software Packages and Others",
      "Other Expenses",
      "Depreciation and Amortization",
      "Consultancy and Professional Charges",
      "Travel Expenses",
      "Communication Expenses",
      "Finance Cost"
    ];
    const totalExpCurr = byName("Total Expenses")[currKey];
    const expenseItems = expenseNames
      .map((n) => byName(n))
      .filter(Boolean)
      .sort((a, b) => b[currKey] - a[currKey])
      .map((m) => ({{
        label: `${{m.Metric}} (${{((m[currKey] / totalExpCurr) * 100).toFixed(1)}}%)`,
        prev: m[prevKey],
        curr: m[currKey]
      }}));
    renderDualBars("expenseBars", expenseItems, "var(--orange)");

    // Key Observations (computed dynamically from CSV data)
    const obsEl = document.getElementById("keyObservations");
    const obsItems = [];
    const signedPct = (val) => (val === null || val === undefined) ? "N/A" : `${{val >= 0 ? "+" : ""}}${{Number(val).toFixed(2)}}%`;
    const pctSpan = (val) => `<span class="${{val >= 0 ? "pos" : "neg"}}">${{signedPct(val)}}</span>`;

    const netProfit = byName("Net Profit");
    const revenue = byName("Revenue from Operations");
    const otherIncome = byName("Other Income");
    const pbe = byName("Profit Before Exceptional Item and Tax");
    const excItem = byName("Exceptional Item (Labour Codes)");

    if (netProfit && revenue) {{
      const npG = netProfit["Growth_%"];
      const revG = revenue["Growth_%"];
      const drivers = [];
      if (otherIncome && otherIncome["Growth_%"] !== null) {{
        drivers.push(`other income (${{signedPct(otherIncome["Growth_%"])}})`);
      }}
      if (rPrev && rCurr && rPrev["Effective Tax Rate %"] !== undefined && rCurr["Effective Tax Rate %"] !== undefined) {{
        const taxDir = rCurr["Effective Tax Rate %"] < rPrev["Effective Tax Rate %"] ? "a lower" : "a higher";
        drivers.push(`${{taxDir}} effective tax rate (${{rPrev["Effective Tax Rate %"]}}% &rarr; ${{rCurr["Effective Tax Rate %"]}}%)`);
      }}
      const driverText = drivers.length ? `, aided by ${{drivers.join(" and ")}}` : "";
      const pace = npG > revG ? "faster" : (npG < revG ? "slower" : "at the same pace as");
      obsItems.push(`<li><strong style="color: var(--text);">Bottom-line vs top-line growth:</strong> Net profit grew ${{pctSpan(npG)}} (${{pace}} than revenue growth of ${{pctSpan(revG)}})${{driverText}}.</li>`);
    }}

    if (excItem && excItem[currKey]) {{
      const pbeText = pbe && pbe["Growth_%"] !== null
        ? `; profit before exceptional item grew ${{pctSpan(pbe["Growth_%"])}}`
        : "";
      obsItems.push(`<li><strong style="color: var(--text);">Exceptional item impact:</strong> ${{currKey}} includes a &#8377;${{fmt(excItem[currKey])}} Cr charge for ${{excItem.Metric}}${{pbeText}}.</li>`);
    }}

    if (rPrev && rCurr && rPrev["Expense Ratio %"] !== undefined && rCurr["Expense Ratio %"] !== undefined) {{
      const prevER = Number(rPrev["Expense Ratio %"]);
      const currER = Number(rCurr["Expense Ratio %"]);
      const erText = prevER === currER
        ? `remained unchanged at ${{currER.toFixed(2)}}%`
        : `moved from ${{prevER.toFixed(2)}}% to ${{currER.toFixed(2)}}%`;
      obsItems.push(`<li><strong style="color: var(--text);">Cost discipline:</strong> Expense ratio ${{erText}} of operating revenue.</li>`);
    }}

    if (expenseItems.length) {{
      const top3 = expenseItems.slice(0, 3).map((e) => e.label).join(", ");
      obsItems.push(`<li><strong style="color: var(--text);">Top expense drivers (${{currKey}}):</strong> ${{top3}}.</li>`);
    }}

    obsEl.innerHTML = obsItems.join("");

    // Full P&L Table
    const plBody = document.getElementById("plBody");
    function renderTable(query = "") {{
      const q = query.toLowerCase();
      plBody.innerHTML = DATA.metrics
        .filter((m) => m.Metric.toLowerCase().includes(q))
        .map((m) => {{
          const g = m["Growth_%"];
          const gHtml = g === null ? `<span style="color:var(--orange)">New</span>`
            : `<span class="${{g >= 0 ? "pos" : "neg"}}">${{g >= 0 ? "+" : ""}}${{g.toFixed(2)}}%</span>`;
          const c = m.Change;
          const cStr = `${{c >= 0 ? "+" : ""}}${{fmt(c)}}`;
          return `
            <tr>
              <td>${{m.Metric}}</td>
              <td>${{fmt(m[prevKey])}}</td>
              <td><strong>${{fmt(m[currKey])}}</strong></td>
              <td>${{cStr}}</td>
              <td>${{gHtml}}</td>
            </tr>
          `;
        }}).join("");
    }}
    renderTable();
    document.getElementById("searchBox").addEventListener("input", (e) => renderTable(e.target.value));

    // Tabs
    document.querySelectorAll(".tab-btn").forEach((btn) => {{
      btn.addEventListener("click", () => {{
        document.querySelectorAll(".tab-btn").forEach((b) => b.classList.remove("active"));
        document.querySelectorAll(".panel").forEach((p) => p.classList.remove("active"));
        btn.classList.add("active");
        document.getElementById(btn.dataset.tab).classList.add("active");
      }});
    }});
  </script>
</body>
</html>
"""

    OUT_HTML.parent.mkdir(parents=True, exist_ok=True)
    OUT_HTML.write_text(html, encoding="utf-8")
    print(f"Dashboard generated at {OUT_HTML}")


if __name__ == "__main__":
    build_dashboard()
