-- =====================================================
-- Paper Trail Books
-- High vs Low Retention Cohort Comparison
-- =====================================================

WITH completed_purchases AS (

    SELECT DISTINCT

        customer_id,

        DATE(event_timestamp) AS purchase_date,

        DATE(
            event_timestamp,
            'start of month'
        ) AS purchase_month

    FROM events

    WHERE event_name = 'Purchase'
      AND order_status = 'Completed'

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

cohort_sizes AS (

    SELECT

        cohort_month,

        COUNT(DISTINCT customer_id) AS cohort_size

    FROM customer_cohorts

    GROUP BY cohort_month

),

month_one_retention AS (

    SELECT

        cohort_month,

        COUNT(DISTINCT customer_id) AS month_one_customers

    FROM customer_activity

    WHERE cohort_index = 1

    GROUP BY cohort_month

),

cohort_performance AS (

    SELECT

        s.cohort_month,

        s.cohort_size,

        COALESCE(m.month_one_customers, 0)
            AS month_one_customers,

        ROUND(

            100.0 * COALESCE(m.month_one_customers, 0)
            / s.cohort_size,

            2

        ) AS month_one_retention_pct,

        CASE

            WHEN CAST(STRFTIME('%m', s.cohort_month) AS INTEGER)
                 IN (1, 3, 5, 7)

            THEN 'High Retention Group'

            ELSE 'Low Retention Group'

        END AS retention_segment

    FROM cohort_sizes s

    LEFT JOIN month_one_retention m

        ON s.cohort_month = m.cohort_month

),

ranked_cohorts AS (

    SELECT

        *,

        RANK() OVER (
            ORDER BY month_one_retention_pct DESC
        ) AS best_rank,

        RANK() OVER (
            ORDER BY month_one_retention_pct ASC
        ) AS worst_rank

    FROM cohort_performance

)
SELECT

    retention_segment,

    COUNT(*) AS total_cohorts,

    SUM(cohort_size) AS total_customers,

    ROUND(
        AVG(month_one_retention_pct),
        2
    ) AS avg_m1_retention_pct,

    ROUND(
        MIN(month_one_retention_pct),
        2
    ) AS min_m1_retention_pct,

    ROUND(
        MAX(month_one_retention_pct),
        2
    ) AS max_m1_retention_pct

FROM cohort_performance

GROUP BY retention_segment

ORDER BY avg_m1_retention_pct DESC;