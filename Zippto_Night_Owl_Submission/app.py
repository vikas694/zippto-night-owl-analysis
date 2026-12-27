import os
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Zippto Night Owl", layout="wide")
st.title("Zippto Night Owl — Performance Dashboard")
st.caption(
    "Delivered orders since 28 September 2026. Night = 00:00 to 03:59 IST. "
    "Repeat-customer share is calculated within the current filtered selection."
)

DATA_FILE = "outputs/dashboard_data.csv"
STORE_NIGHT_FILE = "outputs/store_night_costs.csv"
EXPERIMENT_FILE = "outputs/experiment_summary.csv"

if not os.path.exists(DATA_FILE) or not os.path.exists(STORE_NIGHT_FILE):
    st.error(
        "Updated dashboard files are missing. Run notebooks 01, 02 and 03 in order "
        "to regenerate dashboard_data.csv, store_night_costs.csv and experiment_summary.csv."
    )
    st.stop()


@st.cache_data  # Read each file once so the filters respond faster.
def load(path):
    return pd.read_csv(path)


df = load(DATA_FILE)
store_nights = load(STORE_NIGHT_FILE)

required_order_columns = {
    "customer_key", "store_id", "order_date", "city", "hour", "hour_band",
    "period", "week", "experiment_group", "gmv", "cm_before_store_cost",
    "store_cost_per_order", "contribution_margin", "delivered_minutes", "promised_minutes"
}
if not required_order_columns.issubset(df.columns):
    st.error("Dashboard data is from an older version. Please rerun notebook 02, then notebook 03.")
    st.stop()
if not {"city", "week", "fixed_store_cost", "night_order_count", "is_idle_store_night"}.issubset(store_nights.columns):
    st.error("The store-night cost file is from an older version. Please rerun notebook 02.")
    st.stop()

# ---- Filters ----
st.sidebar.header("Filters")


def pick(label, column):
    options = sorted(df[column].dropna().unique())
    return st.sidebar.multiselect(label, options, default=options)


cities = pick("City", "city")
hour_bands = pick("Hour band", "hour_band")
hours = st.sidebar.slider("Hour of day", 0, 23, (0, 23))
weeks = pick("Week", "week")
groups = pick("Experiment group", "experiment_group")
period = st.sidebar.selectbox("Time period", ["All", "Night", "Day"])

# Fixed store costs are included only when the selection contains the complete
# 00:00–03:59 period and all experiment groups. Shared costs are not attributed
# to a single experiment group.
all_groups_selected = set(groups) == set(df["experiment_group"].dropna().unique())
full_night_window_selected = (
    hours[0] <= 0 and hours[1] >= 3 and "00-04" in hour_bands
)
can_include_shared_fixed_cost = all_groups_selected and full_night_window_selected

selected_store_nights = store_nights[
    store_nights["city"].isin(cities) & store_nights["week"].isin(weeks)
]
selected_fixed_store_cost = selected_store_nights["fixed_store_cost"].sum()

# Apply the user-selected filters to order rows.
data = df[
    df["city"].isin(cities)
    & df["hour"].between(*hours)
    & df["week"].isin(weeks)
    & df["experiment_group"].isin(groups)
]
data = data[data["hour_band"].isin(hour_bands)]
if period != "All":
    data = data[data["period"] == period]

if data.empty:
    st.warning("No orders match these filters.")
    st.stop()


def summary(d, include_shared_fixed_cost=True):
    """Summarise the selected orders and include idle store-night costs when valid."""
    per_customer = d.groupby("customer_key").size()
    has_night_orders_in_selection = (d["period"] == "Night").any()

    base_margin_total = d["cm_before_store_cost"].sum()
    fixed_cost_to_subtract = 0.0
    fixed_cost_was_included = False

    if (
        include_shared_fixed_cost
        and can_include_shared_fixed_cost
        and has_night_orders_in_selection
    ):
        # This sum includes store-nights with zero orders.
        fixed_cost_to_subtract = selected_fixed_store_cost
        base_margin_total -= fixed_cost_to_subtract
        fixed_cost_was_included = True

    if fixed_cost_was_included:
        margin_label = "CM per order (incl. all store-night costs)"
    else:
        margin_label = "CM per order (before fixed store cost)"

    return {
        "Orders": f"{len(d):,}",
        "GMV": f"₹{d['gmv'].sum():,.0f}",
        "Average order value": f"₹{d['gmv'].mean():,.2f}",
        margin_label: f"₹{base_margin_total / len(d):,.2f}",
        "Repeat customers (2+ in selection)": f"{(per_customer >= 2).mean() * 100:.2f}%",
        "On time": f"{(d['delivered_minutes'] <= d['promised_minutes']).mean() * 100:.2f}%",
    }


if can_include_shared_fixed_cost:
    st.caption(
        "Night operating margin includes the complete fixed cost of each selected store-night, "
        "including store-nights with zero orders."
    )
else:
    st.caption(
        "This filter selection does not contain the full night window and all experiment groups. "
        "Margin per order is therefore shown before shared fixed store costs."
    )

for column, (name, value) in zip(st.columns(3) + st.columns(3), summary(data).items()):
    column.metric(name, value)

compare, money, experiment, drill = st.tabs(
    ["Night vs Day", "Where money is lost", "Experiment", "Drill-down"]
)

with compare:
    table = {
        p: summary(data[data["period"] == p])
        for p in ["Night", "Day"]
        if (data["period"] == p).any()
    }
    st.table(pd.DataFrame(table))
    st.subheader("Orders by week")
    st.line_chart(data.groupby(["week", "period"]).size().unstack())

with money:
    st.subheader("Order-level margin before fixed store cost by hour (₹)")
    st.caption(
        "The hourly chart shows order-level margin before night-store cost because the fixed cost "
        "is charged per complete store-night, not separately by hour."
    )
    st.bar_chart(data.groupby("hour")["cm_before_store_cost"].mean())

    st.subheader("Contribution margin per order by city and period (₹)")
    city_period = data.groupby(["city", "period"]).agg(
        base_margin_total=("cm_before_store_cost", "sum"),
        order_count=("gmv", "size")
    )
    city_period["fixed_store_cost"] = 0.0
    if can_include_shared_fixed_cost:
        for city_name, period_name in city_period.index:
            if period_name == "Night":
                city_period.loc[(city_name, period_name), "fixed_store_cost"] = (
                    selected_store_nights.loc[
                        selected_store_nights["city"] == city_name, "fixed_store_cost"
                    ].sum()
                )
    city_period["contribution_margin_per_order"] = (
        city_period["base_margin_total"] - city_period["fixed_store_cost"]
    ) / city_period["order_count"]
    st.bar_chart(
        city_period["contribution_margin_per_order"].unstack("period"),
        stack=False
    )

    st.subheader("Contribution margin per order by week (₹)")
    weekly_margin = data.groupby(["week", "period"]).agg(
        base_margin_total=("cm_before_store_cost", "sum"),
        order_count=("gmv", "size")
    )
    weekly_margin["fixed_store_cost"] = 0.0
    if can_include_shared_fixed_cost:
        for week_name, period_name in weekly_margin.index:
            if period_name == "Night":
                weekly_margin.loc[(week_name, period_name), "fixed_store_cost"] = (
                    selected_store_nights.loc[
                        selected_store_nights["week"] == week_name, "fixed_store_cost"
                    ].sum()
                )
    weekly_margin["contribution_margin_per_order"] = (
        weekly_margin["base_margin_total"] - weekly_margin["fixed_store_cost"]
    ) / weekly_margin["order_count"]
    st.line_chart(weekly_margin["contribution_margin_per_order"].unstack("period"))

    st.subheader("Idle store-night costs in the selected period")
    idle = selected_store_nights[selected_store_nights["is_idle_store_night"]]
    st.metric("Store-nights with zero orders", f"{len(idle):,}")
    st.metric("Cost of zero-order store-nights", f"₹{idle['fixed_store_cost'].sum():,.0f}")
    st.dataframe(
        selected_store_nights.groupby("city").agg(
            store_nights=("fixed_store_cost", "size"),
            night_orders=("night_order_count", "sum"),
            total_fixed_cost=("fixed_store_cost", "sum"),
            zero_order_store_nights=("is_idle_store_night", "sum")
        ).reset_index(),
        hide_index=True
    )

with experiment:
    st.subheader("Filtered order summary by group (descriptive only)")
    st.caption(
        "These group summaries exclude shared fixed store costs. The official experiment comparison "
        "uses every assigned customer, including those with zero orders, and is shown below."
    )
    by_group = {
        g: summary(data[data["experiment_group"] == g], include_shared_fixed_cost=False)
        for g in sorted(data["experiment_group"].unique())
    }
    st.table(pd.DataFrame(by_group))
    if os.path.exists(EXPERIMENT_FILE):
        st.subheader("Official test result (all assigned users; sidebar filters do not apply)")
        st.dataframe(load(EXPERIMENT_FILE), hide_index=True)

with drill:
    city = st.selectbox("Choose a city", sorted(data["city"].unique()))
    one_city = data[data["city"] == city]
    st.caption(
        "Detailed hour and week breakdowns show order-level margin before fixed store cost. "
        "The headline operating margin includes complete store-night costs."
    )
    for label, column in [("By hour", "hour"), ("By week", "week")]:
        st.subheader(f"{city}: {label.lower()}")
        st.dataframe(one_city.groupby(column).agg(
            orders=("gmv", "size"),
            avg_order_value=("gmv", "mean"),
            margin_before_fixed_store_cost=("cm_before_store_cost", "mean")
        ).round(2))
    with st.expander("See individual orders (first 1,000)"):
        st.caption("The per-order CM column includes the allocation for that occupied store-night. Costs from zero-order store-nights are included in aggregate operating margin, not attached to an individual order.")
        order_view = one_city.drop(columns="customer_key").head(1000).rename(columns={
            "contribution_margin": "CM after occupied store-night allocation"
        })
        st.dataframe(order_view, hide_index=True)
