# ============================================================
# PAPER TRAIL BOOKS
# Customer Retention & Cohort Analytics
# Synthetic Dataset Generator
# Target: Exactly 10,000 Rows
# ============================================================

import pandas as pd
import numpy as np
import random

# ============================================================
# 1. CONFIGURATION
# ============================================================

SEED = 42

random.seed(SEED)
np.random.seed(SEED)

TARGET_ROWS = 10_000
TOTAL_CUSTOMERS = 700

OUTPUT_FILE = "paper_trail_books_analytics.csv"

START_DATE = pd.Timestamp("2025-01-01")
END_DATE = pd.Timestamp("2025-11-30")

# ============================================================
# 2. DATA DEFINITIONS
# ============================================================

acquisition_channels = [
    "Organic Search",
    "Paid Ads",
    "Social Media",
    "Email",
    "Referral"
]

channel_probabilities = [
    0.30,
    0.22,
    0.18,
    0.18,
    0.12
]

regions = [
    "North",
    "South",
    "East",
    "West"
]

categories = [
    "Fiction",
    "Technology",
    "Business",
    "Academic",
    "Self-Help",
    "Children"
]

products = {
    "Fiction": [
        "The Silent Library",
        "Midnight Letters",
        "The Last Chapter"
    ],

    "Technology": [
        "Python for Everyone",
        "Data Science Handbook",
        "AI Fundamentals"
    ],

    "Business": [
        "Startup Strategy",
        "Modern Leadership",
        "The Lean Business"
    ],

    "Academic": [
        "Statistics Essentials",
        "Research Methods",
        "Economics Basics"
    ],

    "Self-Help": [
        "Mindful Living",
        "Focus Better",
        "Atomic Habits Workbook"
    ],

    "Children": [
        "Little Explorers",
        "Storytime Adventures",
        "Magic Forest"
    ]
}

event_stages = [
    "Website Visit",
    "Product View",
    "Add to Cart",
    "Checkout",
    "Purchase"
]

# ============================================================
# 3. CUSTOMER GENERATION
# ============================================================

customers = []

cohort_months = pd.date_range(
    start="2025-01-01",
    end="2025-08-01",
    freq="MS"
)

for i in range(1, TOTAL_CUSTOMERS + 1):

    customer_id = f"CUST_{i:05d}"

    cohort_month = random.choice(
        cohort_months
    )

    signup_date = (
        cohort_month
        + pd.Timedelta(
            days=random.randint(0, 20)
        )
    )

    # Assign the FIRST PURCHASE DATE ONCE
    first_purchase_date = (
        cohort_month
        + pd.Timedelta(
            days=random.randint(1, 25)
        )
    )

    acquisition_channel = np.random.choice(
        acquisition_channels,
        p=channel_probabilities
    )

    region = random.choice(regions)

    # Plant retention groups
    if cohort_month.month in [1, 3, 5, 7]:

        retention_group = "High Retention"

    else:

        retention_group = "Low Retention"

    customers.append({

        "customer_id": customer_id,

        "signup_date": signup_date,

        "cohort_month": cohort_month,

        "first_purchase_date": first_purchase_date,

        "acquisition_channel": acquisition_channel,

        "region": region,

        "retention_group": retention_group

    })

customers_df = pd.DataFrame(customers)

# ============================================================
# 4. PLANTED RETENTION PATTERN
# ============================================================

retention_probabilities = {

    "High Retention": {

        1: 0.75,

        2: 0.60,

        3: 0.50

    },

    "Low Retention": {

        1: 0.30,

        2: 0.18,

        3: 0.10

    }

}

# ============================================================
# 5. EVENT GENERATION VARIABLES
# ============================================================

all_events = []

event_counter = 1

session_counter = 1

order_counter = 1

# ============================================================
# 6. FUNCTION TO GENERATE PURCHASE SESSION
# ============================================================

def generate_purchase_session(
    customer,
    purchase_date
):

    global event_counter

    global session_counter

    global order_counter

    session_id = (
        f"SESS_{session_counter:06d}"
    )

    session_counter += 1

    order_id = (
        f"ORD_{order_counter:06d}"
    )

    order_counter += 1

    category = random.choice(
        categories
    )

    product_name = random.choice(
        products[category]
    )

    product_id = (
        f"PROD_{categories.index(category) + 1}_"
        f"{products[category].index(product_name) + 1}"
    )

    quantity = random.choices(
        [1, 2, 3],
        weights=[0.80, 0.17, 0.03]
    )[0]

    unit_price = random.choice(
        [500, 750, 900, 1200, 1500, 1800, 2200]
    )

    discount_rate = random.choice(
        [0.00, 0.05, 0.10, 0.15, 0.20]
    )

    gross_revenue = (
        quantity * unit_price
    )

    net_revenue = round(
        gross_revenue
        * (1 - discount_rate),
        2
    )

    event_time = pd.Timestamp(
        purchase_date
    )

    session_events = []

    for stage_number, event_name in enumerate(
        event_stages
    ):

        timestamp = (
            event_time
            + pd.Timedelta(
                minutes=stage_number * 3
            )
        )

        is_purchase = (
            event_name == "Purchase"
        )

        event = {

            "event_id": (
                f"EVT_{event_counter:07d}"
            ),

            "customer_id": (
                customer["customer_id"]
            ),

            "session_id": session_id,

            "event_timestamp": timestamp,

            "event_name": event_name,

            "order_id": (
                order_id
                if is_purchase
                else None
            ),

            "product_id": (
                product_id
                if event_name != "Website Visit"
                else None
            ),

            "product_name": (
                product_name
                if event_name != "Website Visit"
                else None
            ),

            "product_category": (
                category
                if event_name != "Website Visit"
                else None
            ),

            "quantity": (
                quantity
                if is_purchase
                else None
            ),

            "unit_price": (
                unit_price
                if is_purchase
                else None
            ),

            "discount_rate": (
                discount_rate
                if is_purchase
                else None
            ),

            "gross_revenue": (
                gross_revenue
                if is_purchase
                else None
            ),

            "net_revenue": (
                net_revenue
                if is_purchase
                else None
            ),

            "order_status": (
                "Completed"
                if is_purchase
                else None
            ),

            "acquisition_channel": (
                customer["acquisition_channel"]
            ),

            "region": (
                customer["region"]
            )

        }

        session_events.append(
            event
        )

        event_counter += 1

    return session_events

# ============================================================
# 7. GENERATE FIRST PURCHASES
# ============================================================

purchase_events = []

for _, customer in customers_df.iterrows():

    # Use the assigned first purchase date.
    first_purchase_date = (
        customer["first_purchase_date"]
    )

    session = generate_purchase_session(
        customer,
        first_purchase_date
    )

    purchase_events.extend(
        session
    )

# ============================================================
# 8. GENERATE REPEAT PURCHASES
#    USING THE PLANTED RETENTION PATTERN
# ============================================================

for _, customer in customers_df.iterrows():

    # Use the same first purchase date.
    first_purchase_date = (
        customer["first_purchase_date"]
    )

    retention_group = (
        customer["retention_group"]
    )

    for month_index in [1, 2, 3]:

        probability = (
            retention_probabilities[
                retention_group
            ][month_index]
        )

        if random.random() < probability:

            repeat_purchase_date = (
                first_purchase_date
                + pd.DateOffset(
                    months=month_index
                )
                + pd.Timedelta(
                    days=random.randint(0, 20)
                )
            )

            session = generate_purchase_session(
                customer,
                repeat_purchase_date
            )

            purchase_events.extend(
                session
            )

# ============================================================
# 9. VALIDATE PURCHASE EVENTS BEFORE ADDING
# ============================================================

if len(purchase_events) > TARGET_ROWS:

    raise ValueError(
        "Purchase events exceed the 10,000 row limit. "
        "Reduce TOTAL_CUSTOMERS or retention probabilities."
    )

all_events.extend(
    purchase_events
)

# ============================================================
# 10. GENERATE NON-PURCHASE SESSIONS
# ============================================================

while len(all_events) < TARGET_ROWS:

    customer = customers_df.sample(
        n=1
    ).iloc[0]

    session_id = (
        f"SESS_{session_counter:06d}"
    )

    session_counter += 1

    session_date = (
        START_DATE
        + pd.Timedelta(
            days=random.randint(
                0,
                (END_DATE - START_DATE).days
            )
        )
    )

    # Browsing sessions stop at different stages.
    max_stage = random.choices(
        [1, 2, 3, 4],
        weights=[0.20, 0.35, 0.30, 0.15]
    )[0]

    stages = event_stages[
        :max_stage
    ]

    category = random.choice(
        categories
    )

    product_name = random.choice(
        products[category]
    )

    product_id = (
        f"PROD_{categories.index(category) + 1}_"
        f"{products[category].index(product_name) + 1}"
    )

    for stage_number, event_name in enumerate(
        stages
    ):

        # Prevent exceeding the target row count.
        if len(all_events) >= TARGET_ROWS:

            break

        event = {

            "event_id": (
                f"EVT_{event_counter:07d}"
            ),

            "customer_id": (
                customer["customer_id"]
            ),

            "session_id": session_id,

            "event_timestamp": (
                session_date
                + pd.Timedelta(
                    minutes=stage_number * 3
                )
            ),

            "event_name": event_name,

            "order_id": None,

            "product_id": (
                product_id
                if event_name != "Website Visit"
                else None
            ),

            "product_name": (
                product_name
                if event_name != "Website Visit"
                else None
            ),

            "product_category": (
                category
                if event_name != "Website Visit"
                else None
            ),

            "quantity": None,

            "unit_price": None,

            "discount_rate": None,

            "gross_revenue": None,

            "net_revenue": None,

            "order_status": None,

            "acquisition_channel": (
                customer["acquisition_channel"]
            ),

            "region": (
                customer["region"]
            )

        }

        all_events.append(
            event
        )

        event_counter += 1

# ============================================================
# 11. CREATE FINAL DATAFRAME
# ============================================================

df = pd.DataFrame(
    all_events
)

# Keep exactly 10,000 rows
df = df.iloc[
    :TARGET_ROWS
].copy()

# Sort records chronologically
df = df.sort_values(
    "event_timestamp"
).reset_index(
    drop=True
)

# ============================================================
# 12. VALIDATE DATASET
# ============================================================

assert len(df) == 10_000, (
    "Dataset must contain exactly 10,000 rows."
)

assert df.shape[1] == 17, (
    "Dataset must contain exactly 17 columns."
)

assert df["event_id"].is_unique, (
    "Event IDs must be unique."
)

assert df["customer_id"].notna().all(), (
    "Customer IDs cannot be null."
)

assert df["session_id"].notna().all(), (
    "Session IDs cannot be null."
)

assert df["event_timestamp"].notna().all(), (
    "Event timestamps cannot be null."
)

assert df["discount_rate"].dropna().between(
    0, 1
).all(), (
    "Discount rate must be between 0 and 1."
)

assert df["quantity"].dropna().gt(
    0
).all(), (
    "Quantity must be positive."
)

assert df["net_revenue"].dropna().ge(
    0
).all(), (
    "Net revenue cannot be negative."
)

# ============================================================
# 13. VALIDATE PURCHASE REVENUE
# ============================================================

purchase_df = df[
    df["event_name"] == "Purchase"
].copy()

purchase_df["calculated_gross"] = (
    purchase_df["quantity"]
    * purchase_df["unit_price"]
)

purchase_df["calculated_net"] = (
    purchase_df["gross_revenue"]
    * (1 - purchase_df["discount_rate"])
)

assert np.allclose(
    purchase_df["gross_revenue"],
    purchase_df["calculated_gross"]
), (
    "Gross revenue calculation error."
)

assert np.allclose(
    purchase_df["net_revenue"],
    purchase_df["calculated_net"]
), (
    "Net revenue calculation error."
)

# ============================================================
# 14. EXPORT DATASET
# ============================================================

df.to_csv(
    OUTPUT_FILE,
    index=False
)

# ============================================================
# 15. SUMMARY REPORT
# ============================================================

print("\n" + "=" * 60)

print(
    "PAPER TRAIL BOOKS DATASET GENERATED SUCCESSFULLY"
)

print("=" * 60)

print(
    f"\nTotal Rows: {len(df):,}"
)

print(
    f"Total Columns: {df.shape[1]}"
)

print(
    "\nUnique Customers:",
    df["customer_id"].nunique()
)

print(
    "Unique Sessions:",
    df["session_id"].nunique()
)

print(
    "Unique Orders:",
    df["order_id"].nunique()
)

print(
    "Purchase Events:",
    df["event_name"].eq("Purchase").sum()
)

print(
    "Total Net Revenue:",
    round(
        df["net_revenue"].sum(),
        2
    )
)

print(
    "Average Order Value:",
    round(
        df["net_revenue"].sum()
        / df["order_id"].nunique(),
        2
    )
)

print(
    "\nEvent Distribution:"
)

print(
    df["event_name"].value_counts()
)

print(
    "\nDataset saved successfully:"
)

print(
    OUTPUT_FILE
)

print("=" * 60)