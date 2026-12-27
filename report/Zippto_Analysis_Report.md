# Zippto Night Owl — Data Analysis Report

**Decision:** Do not expand blanket free delivery for midnight–4 AM orders yet. Night demand exists, and customers repeat, but the current night unit economics are negative. Test targeted changes only with a contribution-margin guardrail.

## Executive findings

- Night orders are **16.89%** of delivered orders since launch.
- Night AOV is **₹475.08**, compared with **₹575.30** during the day.
- Night on-time delivery is **80.31%**, compared with **66.58%** during the day.
- Night contribution margin is **−₹21.52/order**, while day contribution margin is **+₹97.17/order**.
- Free delivery increased night orders per assigned customer by **14.85%**. The experiment-group difference in night margin before shared fixed store cost was **−₹12.48 per assigned user**.

## M1 — Data quality

| Check | Result | Treatment |
|---|---:|---|
| Raw order rows | 340,249 | Starting point |
| Exact duplicate rows | 1,133 | Removed |
| Extra rows from repeated order IDs | 2,569 | One row retained per order ID |
| Total duplicate rows removed | 3,702 | Counted both duplicate types transparently |
| Test orders removed | 900 | Excluded from business analysis |
| Raw rows with UTC timestamps | 102,224 | Converted UTC → IST |
| Cleaned rows, all statuses | 335,647 | Deliveries, refunds and cancellations retained |
| Cleaned delivered orders | 316,981 | Used for delivery and margin analysis |
| Refund rows | 10,005 | Kept separately and linked using parent order ID |

City spellings were standardised: Bengaluru/Bangalore/BLR → Bengaluru; Mumbai/Bombay → Mumbai; Gurugram/Gurgaon → Gurugram; Hyderabad/Hyd → Hyderabad. Timestamps without `Z` were treated as local IST; timestamps ending in `Z` were converted from UTC to IST. Refund records ending in `-R` were linked to their original order by removing that suffix. All 10,005 refund rows linked to a delivered parent order.

### Issue log

| Issue | Rows affected | Fix | Rows before | Rows after |
|---|---:|---|---:|---:|
| Exact duplicate rows | 1,133 | Kept one copy | 340,249 | 339,116 |
| Same order_id from two source systems | 2,569 | Kept one row per order_id | 339,116 | 336,547 |
| Test orders | 900 | Removed | 336,547 | 335,647 |
| City spelling, case or spaces | 102,359 | Mapped to 4 city names | 340,249 | 340,249 |
| UTC timestamps | 102,224 | Converted to IST | 340,249 | 340,249 |
| Refunds as negative rows | 10,005 | Kept, linked to parent order | 335,647 | 335,647 |
| Blank delivered_minutes | 18,666 | Expected for refunds and cancellations | 335,647 | 335,647 |

## M2 — Unit economics

The cost sheet defines net revenue as:

`Net revenue = 0.22 × (GMV − discount) + delivery fee`

Contribution margin subtracts rider cost and ₹7 packaging per order. For night delivery, the fixed ₹2,300 cost is first assigned to each **store-night**. For a store-night with orders, its ₹2,300 is divided only among the orders from that same store on that same night. The analysis builds all 16 night-enabled stores across 56 nights (28 September–22 November 2026), so store-nights with zero orders are not dropped. Their costs are kept as idle store-night costs and are still subtracted when calculating the total night-service contribution margin. Total fixed night-store cost is **₹20,60,800**.

| Measure | Night | Day |
|---|---:|---:|
| Orders since launch | 29,343 | 144,383 |
| AOV | ₹475.08 | ₹575.30 |
| On-time delivery | 80.31% | 66.58% |
| Net revenue per order | ₹113.71 | ₹138.99 |
| Rider cost per order | ₹58.00 | ₹34.81 |
| Packaging per order | ₹7.00 | ₹7.00 |
| Average full fixed night-store cost per night order (total cost ÷ night orders) | ₹70.23 | ₹0.00 |
| Contribution margin per order | **−₹21.52** | **+₹97.17** |

### City night contribution margin per order

| City | Night orders | Fixed night-store cost | CM/order |
|---|---:|---:|---:|
| Hyderabad | 5,061 | ₹5,15,200 | **−₹52.14** |
| Gurugram | 5,239 | ₹5,15,200 | **−₹50.65** |
| Mumbai | 8,973 | ₹5,15,200 | **−₹9.41** |
| Bengaluru | 10,070 | ₹5,15,200 | **−₹1.77** |

Hyderabad has the most negative night margin per order. Bengaluru is closest to break-even.

### Contribution margin per order (₹) by hour band and city

| Hours (IST) | Bengaluru | Gurugram | Hyderabad | Mumbai |
|---|---:|---:|---:|---:|
| 00-04 | -1.77 | -50.65 | -52.14 | -9.41 |
| 04-08 | 100.88 | 95.82 | 99.90 | 96.56 |
| 08-12 | 97.19 | 98.52 | 96.47 | 97.80 |
| 12-16 | 99.62 | 98.96 | 98.05 | 98.52 |
| 16-20 | 96.97 | 98.29 | 97.89 | 97.32 |
| 20-24 | 94.44 | 95.43 | 95.72 | 95.52 |

Only the 00-04 band loses money, in all four cities.

## M3 — Answers to the 12 questions

| Q | Answer |
|---|---|
| 1. Cleaned delivered orders, all 16 weeks | **316,981** |
| 2. Net GMV by city since launch (ranked) | Bengaluru ₹32,123,771.74; Mumbai ₹29,164,027.49; Gurugram ₹17,017,372.66; Hyderabad ₹16,815,852.52 |
| 3. Night share since launch | **16.89%** (29,343 of 173,726 delivered orders) |
| 4. Night/day AOV | **₹475.08 / ₹575.30** |
| 5. Night/day on-time rate | **80.31% / 66.58%** |
| 6. Night/day CM per order | **−₹21.52 / +₹97.17** |
| 7. Worst city by night CM/order | **Hyderabad (−₹52.14)** |
| 8. Night repeat rate | **85.72%** (7,687 of 8,968 night customers) |
| 9. Refund rate, night/day | **2.72% / 1.81%** |
| 10. Duplicate order rows removed | **3,702** (1,133 exact + 2,569 repeated-ID extras) |
| 11. Raw rows with UTC timestamps | **102,224** |
| 12. Night orders per assigned user: free vs control | **0.7467 vs 0.6501**, lift **+14.85%** |

### Queries

The queries are pandas code. They use `delivered` (cleaned delivered orders), `recent` (delivered since launch, with cost columns), `night` and `day` (subsets of `recent`), and `refunds`, as built in notebooks 01–03.

```python
# Q1
len(delivered)
# Q2
(recent.groupby('city')['gmv'].sum() - refunds_with_city.groupby('city')['gmv'].sum().abs()).sort_values(ascending=False)
# Q3
len(night) / len(recent) * 100
# Q4
night['gmv'].mean(); day['gmv'].mean()
# Q5
(night['delivered_minutes'] <= night['promised_minutes']).mean() * 100   # same for day
# Q6: use recent after its margin columns are created
night_cost_view = recent[recent['period'] == 'Night']
day_cost_view = recent[recent['period'] == 'Day']
night_cm_per_order = (night_cost_view['cm_before_store_cost'].sum() - store_nights['fixed_store_cost'].sum()) / len(night_cost_view)
day_cm_per_order = day_cost_view['cm_before_store_cost'].mean()
# Q7: subtract each city's complete store-night cost, including idle store-nights
city_night_cm = (night_cost_view.groupby('city')['cm_before_store_cost'].sum() - store_nights.groupby('city')['fixed_store_cost'].sum()) / night_cost_view.groupby('city').size()
city_night_cm.sort_values()
# Q8
(night.groupby('customer_id').size() >= 2).mean() * 100
# Q9
refunds_with_period.groupby('period')['gmv'].sum().abs() / recent.groupby('period')['gmv'].sum() * 100
# Q10
exact_duplicates_removed + repeated_id_rows_removed
# Q11
orders_raw['created_at'].astype(str).str.endswith('Z').sum()
# Q12
customer_results.groupby('experiment_group')['night_orders'].mean()   # includes users with 0 orders
```

## M4 — Experiment readout

The assignment included 42,000 customers: 21,098 free-delivery and 20,902 control. City balance check p-value was 0.4925. Pre-launch order history averaged 3.408 in the free-delivery group and 3.414 in control (p = 0.8257). These checks are consistent with comparable groups on the measured attributes; they do not prove balance on every possible characteristic.

| Outcome | Free delivery | Control | Difference / interpretation |
|---|---:|---:|---|
| Night conversion | 21.53% | 21.18% | +0.35 percentage points; 95% CI −0.43 to +1.14 pp; p = 0.377 (not significant) |
| Night orders per assigned user | 0.7467 | 0.6501 | +14.85%; 95% CI for absolute difference +0.0670 to +0.1262; p < 0.001 |
| AOV among night buyers | ₹473.89 | ₹474.34 | Difference −₹0.45; 95% CI −₹6.45 to +₹5.56; p = 0.885 |
| Night CM before fixed store cost per assigned user | — | — | Difference −₹12.48; 95% CI −₹14.16 to −₹10.80; p < 0.001 |


Frequency lift by week declined from 36.57% in Week 1 to approximately zero in Week 8 (−0.03%). This is consistent with an early novelty effect fading, although the weekly comparisons are descriptive and were not individually tested for significance.

**Interpretation:** free delivery increased repeat frequency among assigned customers, but it did not significantly increase conversion or AOV, and it reduced margin. The extra orders are not enough to justify a blanket subsidy under the current cost structure.

### Could the result be wrong?

The 21,098 / 20,902 split is consistent with 50/50 (p = 0.339). The experiment margin comparison excludes shared fixed store cost because Zippto pays that cost regardless of whether an individual assigned customer orders. Before fixed store cost, the night margin difference is **−₹12.48** per assigned user (95% CI −₹14.16 to −₹10.80; p < 0.001). Full night-service profitability is assessed separately in M2, with every store-night included, including those with zero orders.

## M5 — Dashboard

The Streamlit dashboard shows orders, GMV, AOV, margin per order, repeat-customer share and on-time delivery. Filters include city, hour band, hour, week, experiment group and Night/Day. When the full 00:00–03:59 window and all experiment groups are selected, the dashboard subtracts the complete fixed cost for the selected store-nights, including zero-order store-nights. Partial-window or experiment-group selections show margin before shared fixed store cost, rather than incorrectly assigning a shared cost to a subset. The repeat-customer share means customers with 2+ orders in the current filtered selection; the challenge night repeat rate is reported separately. The official experiment result uses all assigned users, including those with zero orders. The dashboard also shows the count and cost of idle store-nights. Start it with `streamlit run app.py`.

## M6 — CFO memo

**To:** Chief Financial Officer  
**Subject:** Decision on midnight–4 AM delivery and free-delivery subsidy

**Recommendation:** Do not roll out blanket free delivery at night. Retain the service only as a controlled, targeted operation while testing changes that can bring night contribution margin to at least break-even.

**Evidence:** (1) Night orders lose ₹21.52 per order after rider, packaging and all fixed store-night costs, including idle store-nights, compared with +₹97.17 during the day. (2) Night service accounts for 16.89% of delivered orders and has an 85.72% repeat rate, so there is real customer demand. (3) Free delivery raises night orders per assigned user by 14.85%, but the experiment-group difference in night margin before shared fixed store cost is −₹12.48 per assigned user (95% CI −₹14.16 to −₹10.80; p < 0.001). Conversion and AOV differences are not statistically significant.

**Risks:** fixed store costs are sensitive to order density; the experiment runs for only eight weeks; weekly lift faded by Week 8; the current margin definition follows the provided cost sheet and treats refunds separately for the refund-rate/net-GMV questions.

**Next action:** focus operational experiments first in Bengaluru and Mumbai, where night CM is closest to break-even. Test minimum basket thresholds, limited-time offers and higher delivery fees, with a pre-agreed CM/order guardrail. Do not expand in Hyderabad or Gurugram before a credible path to break-even is demonstrated.

## M7 — AI judgment

**Where AI helped:** suggested a checklist of data-quality checks, helped explain pandas operations, and drafted alternative ways to describe the experiment findings.

**How outputs were checked:** totals were recalculated using pandas; duplicate counts were checked separately for exact rows and repeated order IDs; timestamp logic was checked against UTC/IST definitions; margin formula and cost inputs were compared with the supplied cost sheet; experiment denominators included all assigned customers, including zero-order users.

**Where AI was wrong or needed correction:** an earlier version spread a city-wide average store cost across all night orders. That did not represent the cost structure at the store-night level. The corrected approach creates one row for every enabled store and calendar night, divides each occupied store-night's ₹2,300 among only that store-night's orders, and separately retains the cost of idle store-nights. The overall night-service margin still includes all of those costs. Another correction was counting UTC rows on the raw file rather than after deduplication. The experiment analysis also no longer assigns shared fixed store costs to individual experiment customers.

A further review found that the four-week forecast needed an explicit complete-week check. The updated notebook makes that check explicit.

## Bonus

- Night forecast: about **3,570 night orders per week** for the next four weeks (average of the last four weeks).
- Day ordering: **86.31%** of night customers (7,740 of 8,968) also ordered during the day since launch. This is descriptive and does not show that night delivery caused it.

## Limitations and interpretation notes

- Contribution margin follows the exact cost-sheet formula. Refunds are separately measured for net GMV and refund rate; this report does not silently subtract another refund cost from the specified CM formula.
- Fixed store cost is allocated at the store-night level for occupied store-nights. Zero-order store-nights remain in a separate idle-cost total and are included in total night-service contribution margin.
- The AOV experiment comparison is among night buyers only and is therefore conditional on purchasing. Customer-level ITT outcomes are more suitable for the main experiment decision.
- The night forecast is a simple recent-average baseline using the last four complete weeks, not a high-confidence demand forecast. The experiment margin comparison excludes fixed store costs because they are shared operating costs; total night-service profitability includes them separately.
