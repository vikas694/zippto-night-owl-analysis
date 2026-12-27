# Project review and changes

This version updates the Zippto project to use the store-night cost allocation specified in the challenge.

## Changes in this version

1. **Store-night cost allocation:** Notebook 02 creates a complete grid of every night-enabled store and every calendar night in the launch period. Each occupied store-night's ₹2,300 fixed cost is divided only among orders from that same store on that same night.
2. **Zero-order store-nights:** Store-nights with no orders remain in `store_night_costs.csv`. Their costs cannot be attached to an order, so they are tracked as idle fixed costs and still deducted when calculating total Night contribution margin.
3. **City and hour-band margin:** City Night margin and the 00–04 hour-band margin subtract the full fixed cost for all relevant store-nights, including idle ones. The overall Night CM/order and city results therefore continue to include the complete ₹20,60,800 fixed cost pool.
4. **Experiment analysis:** Shared fixed store costs are no longer allocated to individual experiment customers. The customer-level experiment compares night margin before fixed store cost; full night-service profitability is assessed separately in notebook 02.
5. **Dashboard:** `app.py` now reads `store_night_costs.csv`. It includes all selected store-night costs when the complete 00:00–03:59 window and all experiment groups are selected. Partial-night or single-group selections show margin before shared fixed store cost rather than assigning that shared cost to a subset.
6. **Dashboard detail:** The app shows how many store-nights had zero orders and the total cost of those idle store-nights.

## Required regeneration before use

The uploaded project did not contain the source CSV/JSON challenge files in `data/raw/`. Its previous `dashboard_data.csv` did not include store IDs or exact order dates, so it cannot be converted into a reliable store-night allocation after the fact. The old dashboard and experiment CSV snapshots have therefore been removed from this package.

Place the original challenge files in `data/raw/`, run notebooks **01 → 02 → 03** in order, and then start the dashboard with `streamlit run app.py`. Notebook 02 creates the new `dashboard_data.csv`, `store_night_costs.csv`, and margin outputs. Notebook 03 creates the experiment summary without customer-level fixed-cost allocations.

The previously reported aggregate Night CM/order and city Night CM/order remain mathematically unchanged by moving from a city average to store-night allocation, because the total fixed-cost pool and total Night order count are unchanged. Individual order-level store cost allocations do change. The report must be refreshed if rerunning reveals any other source-data differences.
