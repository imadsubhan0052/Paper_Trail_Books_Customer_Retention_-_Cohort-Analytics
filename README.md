
# Paper Trail Books Analytics Project

## Project Overview

Paper Trail Books is an e-commerce analytics project built using a synthetic dataset. The project demonstrates how to generate and document data, analyze customer retention and purchase-funnel behavior with SQL, and present findings in a Power BI dashboard.

The work is organized into three tasks:

1. **Task 1:** Define KPIs, document the data, and generate a synthetic event dataset.
2. **Task 2:** Build SQL queries for cohort retention, funnel conversion, and segment comparison.
3. **Task 3:** Create a Power BI dashboard, write a simulated retention root-cause memo, and document the project handover.

## Project Objectives

- Generate a structured dataset for e-commerce event analysis.
- Define and document business KPIs and dataset fields.
- Measure monthly cohort retention using completed purchases.
- Analyze session-level funnel conversion and drop-offs.
- Compare funnel performance across acquisition channels.
- Visualize results in a three-page Power BI report.
- Document findings, limitations, and report-refresh steps.

## Tools and Technologies

- Python
- SQLite
- SQL
- DB Browser for SQLite
- Power BI Desktop
- Markdown
- GitHub

## Repository Structure

```text
Paper-Trail-Books/
├── README.md
├── generate_paper_trail_dataset.py
├── paper_trail_books_analytics.csv
├── KPI_Definitions.md
├── Data_Dictionary.md
├── database/
│   └── paper_trail_books.db
├── queries/
│   ├── 01_cohort_retention.sql
│   ├── 02_funnel_conversion.sql
│   └── 03_segment_comparison.sql
├── outputs/
│   ├── cohort_retention.csv
│   ├── funnel_conversion.csv
│   └── segment_comparison.csv
├── powerbi/
│   └── Paper_Trail_Books_Dashboard.pbix
└── memo/
    └── retention_root_cause_memo.md
```

## Task 1: Data Generation and Documentation

The first task established the dataset and its documentation.

### Deliverables

- KPI definitions
- Data dictionary
- Python dataset-generation script
- Synthetic event CSV

The dataset contains e-commerce events such as website visits, product views, add-to-cart actions, checkouts, and purchases. It includes customer, session, product, timestamp, order, revenue, and acquisition-channel fields.

The dataset is synthetic and includes intentionally different repeat-purchase patterns across cohorts. It is intended for analytics practice and demonstration, not as evidence about actual customers.

## Task 2: Cohort and Funnel SQL Analysis

The second task used SQLite to analyze customer retention, purchase-funnel conversion, and cohort segments.

### Analyses

- **Monthly cohort retention:** groups customers by their first completed-purchase month and measures repeat purchases in later months.
- **Funnel conversion by channel:** compares sessions reaching each funnel stage, from website visit through purchase.
- **Segment comparison:** compares retention patterns between the defined cohort segments and identifies higher- and lower-retention cohorts.

### SQL Deliverables

SQL scripts are stored in the `queries/` folder. Query results are saved in the `outputs/` folder for validation and use in Power BI.

## Task 3: Power BI Dashboard and Handover

The Power BI report contains three pages.

### 1. Cohort Retention

Displays the cohort retention heatmap, showing retention percentages by cohort month and months since the first completed purchase. It supports comparison of retention patterns across cohorts.

### 2. Funnel Drop-offs

Displays session counts across the purchase journey:

**Website Visit → Product View → Add to Cart → Checkout → Purchase**

The page includes stage conversion and drop-off results. In the supplied funnel results, the largest session-count drop-off is between Product View and Add to Cart.

### 3. Channel Performance

Compares acquisition channels using purchase-session share and visit-to-purchase conversion. The page helps distinguish purchase volume from conversion efficiency.

### Root-Cause Memo

The memo examines a simulated retention difference across cohorts. It uses the cohort results and funnel context to identify patterns, document limitations, and recommend further analysis.

Because the dataset is synthetic, the memo does not claim a real-world business cause.

## Key Definitions

- **Cohort:** customers grouped by the month of their first completed purchase.
- **Retention rate:** the percentage of a cohort that makes a repeat completed purchase in a later cohort month.
- **Funnel conversion:** the percentage of sessions reaching one funnel stage that also reach the next stage.
- **Channel performance:** funnel counts and conversion rates grouped by acquisition channel.

Use consistent definitions in the SQL queries and Power BI report when validating results.

## How to Regenerate the Dataset

Run these steps from the repository root.

1. Make sure Python is installed.
2. Open a terminal in the project folder.
3. Run the generator:

   ```bash
   python generate_paper_trail_dataset.py
   ```

4. Confirm that `paper_trail_books_analytics.csv` has been created or updated.
5. Keep the CSV in the location expected by the SQL scripts and Power BI report.

Regenerating the synthetic dataset may change the results. Rerun the SQL queries and refresh the Power BI report whenever the dataset changes.

## How to Refresh the SQL Outputs

1. Open the SQLite database using DB Browser for SQLite.
2. Import the regenerated CSV into the `events` table, replacing the old data rather than appending duplicate rows.
3. Open and run the SQL scripts in the `queries/` folder.
4. Export the updated query results to the matching files in `outputs/`.
5. Validate the cohort, funnel, and channel results against the source data.

## How to Refresh the Power BI Report

1. Open `powerbi/Paper_Trail_Books_Dashboard.pbix` in Power BI Desktop.
2. If Power BI cannot find a source file, open **Transform data → Data source settings** and update the source path to the current CSV or output files.
3. Select **Home → Refresh**.
4. Validate the Cohort Retention page:
   - Month 0 should be 100% for valid cohorts.
   - Missing future retention periods should remain blank when no follow-up data is available.
5. Validate the Funnel Drop-offs page against the updated SQL results.
6. Validate the Channel Performance page against the channel-level SQL output.
7. Update the memo if the refreshed results change.
8. Save the updated `.pbix` file.

## Project Limitations

The dataset is synthetic and contains simulated retention behavior. The analysis demonstrates data-generation, SQL, dashboarding, and documentation workflows. It should not be treated as evidence about real customers or a real business.

Funnel results show sessions reaching each stage. They do not establish why a session did not progress or prove a cause for the cohort retention patterns.

## Project Status

Tasks 1, 2, and 3 are documented in this repository. The deliverables include the dataset and generator, KPI and data documentation, SQL queries and outputs, Power BI report, and retention root-cause memo.

