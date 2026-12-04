

# Retention Drop: Root Cause Analysis

## Executive Summary

This analysis examines a simulated retention decline in the Paper Trail Books dataset. The cohort retention heatmap shows a clear difference between cohorts with higher and lower repeat-purchase retention.

The most visible early decline is between the January and February 2025 cohorts. Month 1 retention falls from **46.59% for January to 14.81% for February**, a decrease of **31.78 percentage points**. February’s cohort contains 81 customers, compared with 88 customers in January.

The pattern is consistent with the intentionally simulated high- and low-retention cohorts in the generated dataset. It does not establish a real-world business cause.

## Evidence

### Cohort Retention

Month 1 retention varies substantially across the eight cohorts:

| Cohort | Cohort customers | Month 1 retained | Month 1 retention |
|---|---:|---:|---:|
| January 2025 | 88 | 41 | 46.59% |
| February 2025 | 81 | 12 | 14.81% |
| March 2025 | 87 | 49 | 56.32% |
| April 2025 | 70 | 16 | 22.86% |
| May 2025 | 90 | 49 | 54.44% |
| June 2025 | 104 | 21 | 20.19% |
| July 2025 | 92 | 54 | 58.70% |
| August 2025 | 88 | 17 | 19.32% |

The strongest Month 1 retention is in the July cohort at **58.70%**. The lowest is in the February cohort at **14.81%**.

The same difference appears in later months. By Month 3, retention is between **49.43% and 55.56%** for the March, May, and July cohorts, while the February, April, June, and August cohorts range from **6.82% to 12.35%**.

In Month 4, the highest observed retention is **16.09% for March**, while the lowest is **1.43% for April**.

### Funnel Context

The overall funnel contains 2,486 website-visit sessions and 1,566 purchase sessions, giving a visit-to-purchase conversion rate of **62.99%**.

The largest session-count drop-off is between Product View and Add to Cart: **329 sessions** do not reach the next stage. This is a useful area for further investigation, but the overall funnel does not prove that this drop-off caused the cohort retention differences.

### Channel Context

Visit-to-purchase conversion in the supplied channel results ranges from **60.73% for Referral to 64.99% for Email**.

These are funnel conversion rates, not cohort retention rates. The current results do not show that any acquisition channel caused the retention decline.

## Root-Cause Assessment

The observed pattern is a simulated difference in repeat-purchase retention between cohorts. The January, March, May, and July cohorts have substantially higher Month 1 retention than the February, April, June, and August cohorts.

The dataset was generated with intentionally different repeat-purchase patterns for these groups. Therefore, the most supportable explanation is that the retention difference reflects the synthetic pattern built into the dataset, rather than a confirmed issue with a real product, campaign, channel, or customer experience.

The funnel results identify Product View to Add to Cart as the largest overall session-count drop-off. This may be a useful investigation point in a real business, but the available data does not connect that stage directly to the lower-retention cohorts.

## Recommendations

1. **Validate the cohort calculations.** Confirm that cohort sizes count distinct customers and that retention is based on completed repeat purchases, using the same definitions as the SQL query.
2. **Compare cohorts at the same retention age.** Compare Month 1 with Month 1, Month 2 with Month 2, and so on. Do not compare cohorts with different amounts of follow-up data.
3. **Investigate the funnel drop-off.** Review the Product View to Add to Cart stage as a potential area for further analysis, without assuming it is the cause of the retention pattern.
4. **Analyze retention by acquisition channel.** If the data model supports it, calculate cohort retention by channel to see whether channel mix is associated with the differences.
5. **Test an intervention in a real-world setting.** A business could test a product-discovery, onboarding, or follow-up improvement and measure whether repeat-purchase retention changes.
6. **Monitor future cohorts.** Track Month 1 and Month 3 retention consistently and compare results against a defined baseline.

## Limitations

The dataset is synthetic and includes intentionally simulated retention patterns. The results demonstrate a cohort and funnel analysis workflow and should not be treated as evidence about actual customers or a real business.

The funnel data reports sessions reaching each stage. It does not establish why a session did not progress, and the supplied channel conversion rates do not establish the cause of cohort retention differences.

