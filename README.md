# Financial Report Analyst

A Python project that extracts key figures from a company's annual report (PDF),
cleans the data, calculates growth and ratios, visualizes year-wise performance,
and builds an interactive HTML dashboard.

**Live Dashboard:** https://infosys-financial-dashboard.vercel.app/

## Company analysed
Infosys Ltd, Standalone Statement of Profit and Loss, FY2024-25 vs FY2025-26
(source: Infosys Integrated Annual Report 2025-26, from the company's official website).

## Tech stack
Python, Pandas, pdfplumber, Matplotlib, Jupyter Notebook, HTML/CSS/JS (Dashboard)

## Workflow
1. Annual report PDF downloaded from the official investor website (`data/raw/annual_report.pdf`, or cached page text in `data/extracted/pl_page_text.txt`)
2. Profit and Loss page located automatically and text extracted with `pdfplumber` (including exceptional item dash placeholders)
3. Data cleaned with Pandas (commas, brackets for negatives, dashes, stray note numbers, types)
4. Year-over-year growth and financial ratios calculated (including Effective Tax Rate)
5. Five charts created and saved (Revenue, Revenue vs Expenses, Net Profit, Profit Margins, Expense Breakdown)
6. Insight summary (`outputs/summary/insights.md`) and interactive dashboard (`dashboard/index.html`) generated automatically

## Key results (Rs crore)
- Revenue from operations: 1,36,592 to 1,48,819 (+8.95%)
- Total expenses: 1,05,933 to 1,15,407 (+8.94%)
- Profit before exceptional item & tax: 35,441 to 39,903 (+12.59%)
- Exceptional item (Impact of Labour Codes): 0 to 1,146
- Profit before tax: 35,441 to 38,757 (+9.36%)
- Net profit: 25,568 to 29,211 (+14.25%)
- Net profit margin: 18.72% to 19.63%
- Effective tax rate: 27.86% to 24.63%

## Visualisations
### Revenue & Expenses
![Revenue Trend](outputs/charts/revenue.png)
![Revenue vs Expenses](outputs/charts/revenue_vs_expenses.png)

### Profitability & Margins
![Net Profit Trend](outputs/charts/net_profit.png)
![Profit Margins](outputs/charts/margins.png)

### Expense Breakdown
![Expense Breakdown](outputs/charts/expense_breakdown.png)

## Deployment (Interactive Dashboard)
`dashboard/index.html` is a self-contained static HTML/CSS/JS dashboard, so it can be deployed directly on **Vercel** or **GitHub Pages** with no backend required:
- **Vercel:** Import the GitHub repo, set **Root Directory** to `dashboard`, Framework Preset to **Other**, and click **Deploy**.
- **GitHub Pages:** Enable Pages in repository Settings (or copy `dashboard/index.html` to a Pages branch/folder).

## Folder structure
`data (raw, extracted, cleaned)` | `notebooks` | `outputs (charts, summary)` | `dashboard`

## How to run
1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. (Optional) Place the annual report PDF at `data/raw/annual_report.pdf` (if omitted, notebook 01 uses the cached `data/extracted/pl_page_text.txt`).
3. Run notebooks `01_extraction.ipynb`, `02_cleaning.ipynb`, and `03_analysis.ipynb` in order.
4. Regenerate and open the interactive dashboard:
   ```bash
   python dashboard/build_dashboard.py
   ```
   Then open `dashboard/index.html` in any browser.

## Future improvements
- Add Consolidated Statement of Profit and Loss alongside Standalone
- Extend to multi-year (3–5 years) and multi-company comparison (e.g., Infosys vs TCS)
- Build a live Streamlit app if interactive PDF uploads are needed

## Dashboard
Power BI dashboard (dashboard/financial_dashboard.pbix) with four KPI cards, a year slicer, and charts for revenue vs total expenses, profit margins and year-over-year growth.

![Dashboard](dashboard/dashboard_screenshot.png)

## Limitations
- Standalone figures only, not Consolidated
- Only two years of data from one report
- Operating profit is not reported directly, so it was not calculated
- FY2025-26 profit before tax is after an exceptional item (Impact of Labour Codes, Rs 1,146 crore)
- Extraction logic depends on this PDF's layout

## Disclaimer
Educational project. Not investment advice.
