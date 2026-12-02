-- =====================================================
-- Paper Trail Books
-- Monthly Cohort Retention Analysis
-- =====================================================

WITH completed_purchases AS (

    SELECT
        customer_id,
        DATE(event_timestamp) AS purchase_date,
        DATE(event_timestamp, 'start of month') AS purchase_month

    FROM events

    WHERE event_name = 'Purchase'
      AND order_status = 'Completed'

    GROUP BY
        customer_id,
        DATE(event_timestamp)

),

customer_cohorts AS (

    SELECT
        customer_id,
        MIN(purchase_date) AS first_purchase_date,

        DATE(
            MIN(purchase_date),
            'start of month'
        ) AS cohort_month

    FROM completed_purchases

    GROUP BY customer_id

),

customer_activity AS (

    SELECT DISTINCT
        p.customer_id,
        c.cohort_month,
        p.purchase_month,

        (
            (CAST(STRFTIME('%Y', p.purchase_month) AS INTEGER)
             - CAST(STRFTIME('%Y', c.cohort_month) AS INTEGER))
             * 12

            +

            (CAST(STRFTIME('%m', p.purchase_month) AS INTEGER)
             - CAST(STRFTIME('%m', c.cohort_month) AS INTEGER))
        ) AS cohort_index

    FROM completed_purchases p

    JOIN customer_cohorts c
        ON p.customer_id = c.customer_id

),

cohort_size AS (

    SELECT
        cohort_month,
        COUNT(DISTINCT customer_id) AS cohort_customers

    FROM customer_cohorts

    GROUP BY cohort_month

),

retention_data AS (

    SELECT
        cohort_month,
        cohort_index,
        COUNT(DISTINCT customer_id) AS retained_customers

    FROM customer_activity

    GROUP BY
        cohort_month,
        cohort_index

)

SELECT

    r.cohort_month,

    s.cohort_customers,

    r.cohort_index,

    r.retained_customers,

    ROUND(
        100.0 * r.retained_customers
        / s.cohort_customers,
        2
    ) AS retention_rate

FROM retention_data r

JOIN cohort_size s
    ON r.cohort_month = s.cohort_month

ORDER BY
    r.cohort_month,
    r.cohort_index;