# Financial Report Analyst

A Python project that extracts key figures from a company's annual report (PDF),
cleans the data, calculates growth and ratios, and visualizes year-wise performance.

## Company analysed
Infosys Ltd, Standalone Statement of Profit and Loss, FY2024-25 vs FY2025-26
(source: Infosys Integrated Annual Report 2025-26, from the company's official website).

## Tech stack
Python, Pandas, pdfplumber, Matplotlib, Jupyter Notebook, Power BI, Git and GitHub

## Workflow
1. Annual report PDF downloaded from the official investor website
2. Profit and Loss page located and text extracted with pdfplumber
3. Data cleaned with Pandas (commas, brackets for negatives, stray note numbers, data types)
4. Year-over-year growth and ratios calculated
5. Four charts created and saved
6. Insight summary generated automatically

## Key results (Rs crore)
- Revenue from operations: 1,36,592 to 1,48,819 (+8.95%)
- Total expenses: 1,05,933 to 1,15,407 (+8.94%)
- Profit before tax: 35,441 to 38,757 (+9.36%)
- Net profit: 25,568 to 29,211 (+14.25%)
- Net profit margin: 18.72% to 19.63%

## Folder structure
```
financial-report-analyst/
|-- data/
|   |-- raw/           (annual report PDF, not uploaded)
|   |-- extracted/     (text and raw table from the PDF)
|   |-- cleaned/       (cleaned dataset and ratios)
|-- notebooks/         (01_extraction, 02_cleaning, 03_analysis)
|-- outputs/
|   |-- charts/        (4 charts as PNG)
|   |-- summary/       (insights.md)
|-- dashboard/
|-- requirements.txt
|-- README.md
```

## How to run
Install the libraries from requirements.txt, then run notebooks 01, 02, 03 in order.
Place the annual report PDF at data/raw/annual_report.pdf first.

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

## Skills Used
- **Programming:** Python
- **Data handling:** Pandas, data cleaning, data type conversion, duplicate and missing-value checks
- **PDF parsing:** pdfplumber, text extraction, regular expressions (regex)
- **Financial analysis:** year-over-year growth, net profit margin, PBT margin, expense ratio
- **Data visualization:** Matplotlib
- **Business intelligence:** Power BI (KPI cards, slicer, column and bar charts)
- **Tools:** Jupyter Notebook, VS Code, Git and GitHub
- **Documentation:** README writing, automated insight summary

## Author
Aaditya Chaudhari

Data Analytics | Python | Pandas | PDF Parsing | Financial Analysis | Data Visualization
