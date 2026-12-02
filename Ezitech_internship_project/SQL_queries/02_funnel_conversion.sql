-- =====================================================
-- Paper Trail Books
-- Funnel Conversion Analysis by Acquisition Channel
-- =====================================================

WITH session_funnel AS (

    SELECT

        session_id,

        acquisition_channel,

        MAX(CASE
            WHEN event_name = 'Website Visit'
            THEN 1 ELSE 0
        END) AS visit,

        MAX(CASE
            WHEN event_name = 'Product View'
            THEN 1 ELSE 0
        END) AS product_view,

        MAX(CASE
            WHEN event_name = 'Add to Cart'
            THEN 1 ELSE 0
        END) AS add_to_cart,

        MAX(CASE
            WHEN event_name = 'Checkout'
            THEN 1 ELSE 0
        END) AS checkout,

        MAX(CASE
            WHEN event_name = 'Purchase'
             AND order_status = 'Completed'
            THEN 1 ELSE 0
        END) AS purchase

    FROM events

    GROUP BY
        session_id,
        acquisition_channel

),

channel_funnel AS (

    SELECT

        acquisition_channel,

        SUM(visit) AS website_visits,

        SUM(product_view) AS product_views,

        SUM(add_to_cart) AS cart_sessions,

        SUM(checkout) AS checkout_sessions,

        SUM(purchase) AS purchase_sessions

    FROM session_funnel

    GROUP BY acquisition_channel

)

SELECT

    acquisition_channel,

    website_visits,

    product_views,

    cart_sessions,

    checkout_sessions,

    purchase_sessions,

    ROUND(
        100.0 * product_views
        / NULLIF(website_visits, 0),
        2
    ) AS visit_to_product_view_pct,

    ROUND(
        100.0 * cart_sessions
        / NULLIF(product_views, 0),
        2
    ) AS product_to_cart_pct,

    ROUND(
        100.0 * checkout_sessions
        / NULLIF(cart_sessions, 0),
        2
    ) AS cart_to_checkout_pct,

    ROUND(
        100.0 * purchase_sessions
        / NULLIF(checkout_sessions, 0),
        2
    ) AS checkout_to_purchase_pct,

    ROUND(
        100.0 * purchase_sessions
        / NULLIF(website_visits, 0),
        2
    ) AS overall_conversion_pct

FROM channel_funnel

ORDER BY overall_conversion_pct DESC;