# Paper Trail Books
## Customer Retention & Cohort Analytics

### Internship Weak 1 | Task1 & 2

---

## Project Overview

Paper Trail Books is a customer analytics project focused on understanding customer purchasing behavior, sales performance, conversion funnels, and customer retention.

The project uses a synthetic e-commerce event dataset containing **10,000 records**, generated using Python. The dataset includes customer interactions throughout the purchasing journey, from website visits and product views to cart additions, checkout, and completed purchases.

A predefined customer retention pattern has been incorporated into the dataset to support cohort analysis and demonstrate how customer retention can vary between different customer groups.

## Project Objectives

- Define business KPIs for customer, revenue, funnel, and retention analysis.
- Design a structured data dictionary and dataset schema.
- Generate a reproducible synthetic dataset using Python.
- Analyze customer purchasing behavior and repeat purchases.
- Perform cohort-based customer retention analysis.
- Identify conversion funnel performance and drop-off points.
- Prepare the dataset for further analysis using SQL, Python, Tableau, or Power BI.

## Project Deliverables

### 1. KPI Definitions

Business metrics are defined across four major categories:

**Revenue KPIs**
- Total Revenue
- Average Order Value (AOV)
- Revenue per Customer

**Customer KPIs**
- Total Purchasing Customers
- Repeat Customers
- Repeat Purchase Rate
- Purchase Frequency

**Retention KPIs**
- Customer Cohort
- Cohort Size
- Monthly Cohort Retention Rate
- Customer Churn Rate

**Funnel KPIs**
- Session Count
- Stage Conversion Rate
- Funnel Drop-off Rate
- Purchase Conversion Rate

### 2. Data Dictionary & Schema Design

The dataset follows an event-level structure, where each row represents an individual customer interaction.

The schema includes customer, session, event, product, and transaction-related attributes.

Key fields include:

| Column | Description |
|---|---|
| event_id | Unique identifier for each event |
| customer_id | Customer identifier |
| session_id | Session identifier |
| event_timestamp | Date and time of event |
| event_name | Type of customer interaction |
| order_id | Order identifier for purchase events |
| product_id | Product identifier |
| product_name | Product name |
| product_category | Product category |
| quantity | Purchased quantity |
| unit_price | Price per unit |
| discount_rate | Discount percentage in decimal form |
| gross_revenue | Revenue before discount |
| net_revenue | Revenue after discount |
| order_status | Order status |
| acquisition_channel | Customer acquisition source |
| region | Customer region |

### 3. Synthetic Dataset Generation

The dataset is generated using Python with Pandas and NumPy.

The generation script creates:

- 10,000 event records
- 700 synthetic customers
- Customer sessions
- Website visits
- Product views
- Add-to-cart events
- Checkout events
- Purchase events
- Product and pricing information
- Discounts and revenue calculations
- Customer acquisition channels
- Regional information
- Repeat purchase behavior

The generated data is saved as:

`paper_trail_books_analytics.csv`

## Customer Retention Pattern

A planted retention pattern is included to make cohort analysis meaningful.

Customers are assigned to monthly cohorts from January through August 2025.

| Cohort Group | Months | Retention Pattern |
|---|---|---|
| High Retention | January, March, May, July | Higher probability of repeat purchases |
| Low Retention | February, April, June, August | Lower probability of repeat purchases |

### Repeat Purchase Probabilities

| Cohort Type | Month 1 | Month 2 | Month 3 |
|---|---:|---:|---:|
| High Retention | 75% | 60% | 50% |
| Low Retention | 30% | 18% | 10% |

These probabilities are used during dataset generation to simulate repeat purchasing behavior.

Actual retention percentages calculated from the dataset may differ from these probabilities because of random sampling.

## Dataset Structure

The dataset contains the following customer journey events:

1. Website Visit
2. Product View
3. Add to Cart
4. Checkout
5. Purchase

Each purchasing session follows the customer journey, while browsing sessions may contain only a subset of these events.

## Data Quality & Validation

The Python script includes validation checks to ensure:

- Exactly 10,000 rows are generated.
- The dataset contains 17 columns.
- Event IDs are unique.
- Customer, session, and timestamp fields are populated.
- Discount rates remain between 0 and 1.
- Purchase quantities are positive.
- Revenue values are non-negative.
- Gross revenue is calculated correctly.
- Net revenue is calculated after discounts.
- Output data is sorted by event timestamp.


## Task 2: Cohort and Funnel SQL Analysis

In this task I uses SQLite to analyze customer retention, purchasing
behavior, and conversion funnel performance.

### Analyses

- Monthly customer cohort retention
- Funnel conversion by acquisition channel
- High vs Low retention cohort comparison
- Best and worst cohort identification using SQL window functions

### SQL Concepts

- Common Table Expressions (CTEs)
- CASE statements
- Aggregations
- DISTINCT counts
- Date functions
- JOINs
- Window functions (RANK)
- NULL handling with COALESCE and NULLIF

### Results

SQL queries and sample outputs are available in:

- queries/
- outputs/

### Database

The generated CSV dataset is imported into SQLite
and stored in database/paper_trail_books.db.

## Tools & Technologies

- Python
- Pandas
- NumPy
- Jupyter Notebook
- SQL
- Tableau
- Power BI
- Git & GitHub

## Repository Structure

```text
Paper-Trail-Books/
│
├── README.md
├── generate_paper_trail_dataset.py
├── paper_trail_books_analytics.csv
│
├── KPI_&_DataModel_Definitions.md
├── Paper_trail_book_DB
|     └── Paper_trail_book.db
├── SQL_Queries
│     └── 01_cohort_retention.sql
|     └── 02_funnel_conversion.sql    
|     └── best_&_worst_retention.sql
|     └── 03_segment_comparison.sql
├── Outputs
|     └── cohort_retention.md
|     └── funnel_conversion.md
|     └── segment_comparison.md
|
└── requirements.txt
```

## How to Run the Project

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/Paper-Trail-Books.git
```

### 2. Navigate to the Project Directory

```bash
cd Paper-Trail-Books
```

### 3. Install Dependencies

```bash
pip install pandas numpy
```

Or install all dependencies through:

```bash
pip install -r requirements.txt
```

### 4. Run the Dataset Generator

```bash
python generate_paper_trail_dataset.py
```

### 5. Generated Dataset

The script automatically generates:

```text
paper_trail_books_analytics.csv
```

The dataset can then be imported into Python, SQL, Tableau, or Power BI for further analysis.

## Future Work

- Exploratory Data Analysis (EDA)
- SQL-based business analysis
- Revenue and purchasing behavior analysis
- Interactive dashboards in Tableau or Power BI
- Business insights and recommendations

## Project Status

**Task 1: Completed**

- KPI Definitions
- Data Dictionary & Schema Design
- Synthetic Dataset Generation
- Data Quality Validation

**Next Phase:** Exploratory Data Analysis and Customer Retention Analysis.

---

*This project is developed as part of a data analytics internship assignment for Paper Trail Books. The dataset is synthetic and created for analytical and educational purposes.*
