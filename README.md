# Paper Trail Books
## Customer Retention & Cohort Analytics

### Internship Weak 1 Task | Part 1 & Part 2

---

## Project Overview

This project focuses on defining the key performance indicators (KPIs) and designing the data structure required for customer retention and cohort analytics for a fictional bookstore, Paper Trail Books.

The objective is to establish a standardized analytical framework for measuring customer purchasing behavior, revenue performance, repeat purchases, customer retention, and website funnel conversion.

These documentation deliverables form the foundation for the subsequent dataset generation, data analysis, and dashboard development stages.

---

## Project Objectives

- Define business-focused KPIs for revenue, customer behavior, retention, and website funnel performance.
- Establish standardized KPI definitions, calculation formulas, and measurement rules.
- Design a structured data schema suitable for customer and product analytics.
- Document field names, data types, descriptions, and data quality constraints.
- Prepare a consistent foundation for generating a synthetic dataset of 10,000 rows.
- Support future cohort retention and funnel analysis.

---

## Deliverables

### Part 1: KPI Definitions

A documented KPI framework covering the following analytical categories:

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

Each KPI includes its definition, calculation methodology, and business purpose.

### Part 2: Data Dictionary & Schema Design

The data dictionary defines the structure of the planned analytics dataset.

It documents:

- Field names
- Data types
- Field descriptions
- Logical field groupings
- Entity relationships
- Primary and identifying keys
- Data quality rules and constraints
- Derived fields required for retention analysis

The proposed dataset follows an event-level structure, where each row represents a recorded customer event.

---

## Proposed Dataset Schema

The planned dataset is:

`paper_trail_books_analytics.csv`

### Core Fields

| Field | Data Type | Description |
|---|---|---|
| event_id | String | Unique event identifier |
| customer_id | String | Unique customer identifier |
| session_id | String | Website session identifier |
| event_timestamp | Datetime | Timestamp of the customer event |
| event_name | String | Name of the activity performed |
| order_id | String / Null | Transaction identifier when applicable |
| product_id | String / Null | Product identifier |
| product_name | String / Null | Product/book name |
| product_category | String / Null | Product category |
| quantity | Integer / Null | Units purchased |
| unit_price | Float / Null | Unit price before discount |
| discount_rate | Float / Null | Discount percentage stored as a decimal |
| gross_revenue | Float / Null | Revenue before discount |
| net_revenue | Float / Null | Revenue after discount |
| order_status | String / Null | Transaction status |
| acquisition_channel | String | Customer acquisition source |
| region | String | Customer geographic region |

---

## Analytical Use Cases

The documented KPIs and schema are designed to support the following business analyses:

1. Revenue and transaction performance analysis.
2. Customer purchasing frequency and repeat purchase analysis.
3. Monthly customer cohort creation.
4. Customer retention measurement over subsequent months.
5. Customer churn analysis within defined periods.
6. Website funnel conversion analysis.
7. Identification of funnel drop-off points.
8. Comparison of retention behavior across customer cohorts.

---

## Retention Analysis Approach

Customers will be assigned to cohorts based on the month of their first completed purchase.

Retention will be measured by tracking customers from each cohort who make purchases in subsequent calendar months.

The planned derived analytical fields include:

- `first_purchase_date`
- `cohort_month`
- `purchase_month`
- `cohort_index`
- `retained_customer`

These fields will be calculated during the analysis stage rather than necessarily being included in the raw dataset.

---

## Data Quality Standards

The proposed dataset will follow these validation rules:

- Event identifiers must be unique.
- Customer and session identifiers must be consistently formatted.
- Event timestamps must be valid datetime values.
- Quantity must be a positive integer for completed purchases.
- Prices and revenue values must not be negative.
- Discount rates must be between 0 and 1.
- Transaction records must contain appropriate order information.
- Revenue calculations must be mathematically consistent.
- Customer attributes must remain consistent across records belonging to the same customer.
- Funnel metrics must be calculated using unique sessions to avoid double-counting.

---

## Planned Dataset Generation

The next stage of the project involves developing a Python script to generate a synthetic dataset containing 10,000 rows.

The generated dataset will include customer events, transaction information, acquisition attributes, and website funnel activity.

A planted customer retention pattern will be incorporated into the synthetic data to enable the identification and analysis of retention differences across cohorts.

The dataset will be validated to ensure that the planted pattern is measurable and that the data follows the documented schema.

---

## Tools & Technologies

- **Python:** Synthetic dataset generation and future data analysis.
- **CSV:** Dataset storage and exchange format.
- **Markdown:** KPI documentation and data dictionary.
- **Power BI:** Planned visualization and dashboard development.
- **SQL:** Planned analytical querying and KPI calculations.

---

## Project Status

| Component | Status |
|---|---|
| KPI Definitions | Completed - Draft |
| Data Dictionary | Completed - Draft |
| Schema Design | Completed - Draft |
| 10,000-row Dataset Generator | Pending |
| Synthetic Dataset | Pending |
| Data Validation | Pending |
| Cohort Retention Analysis | Pending |
| Funnel Analysis | Pending |
| Power BI Dashboard | Pending |

---

## Conclusion

Parts 1 and 2 establish the analytical foundation for the Paper Trail Books Customer Retention & Cohort Analytics project.

The KPI framework standardizes how business performance will be measured, while the data dictionary and schema define the structure, meaning, and quality requirements of the data.

These documents will guide the development of the synthetic dataset and ensure that subsequent analysis is consistent, interpretable, and aligned with the business objectives.

---

**Project:** Paper Trail Books Customer Retention & Cohort Analytics  
**Task:** Internship Task 1 - Parts 1 & 2  
**Domain:** Data Analytics | Marketing Analytics | Product Analytics
