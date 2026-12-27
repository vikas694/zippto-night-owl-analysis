# Zippto Night Owl — Night delivery analysis

Analysis of Zippto's midnight-to-4 AM delivery launch and free-delivery experiment, using Python, pandas, Jupyter notebooks and Streamlit.

## Project contents

- `notebooks/01_clean_data.ipynb`: data-quality checks and cleaning.
- `notebooks/02_business_metrics_and_questions.ipynb`: unit economics, store-night cost allocation, questions 1–11 and bonus analyses.
- `notebooks/03_experiment_analysis.ipynb`: question 12 and the experiment readout.
- `outputs/store_night_costs.csv`: generated store-by-night cost table, including zero-order store-nights.
- `app.py`: Streamlit dashboard with city, hour-band, hour, week, experiment-group and Night/Day filters.
- `report/`: analysis report, CFO memo and AI judgment. The PDF version is `report/Zippto_Analysis_Report.pdf`.
- `SUBMISSION_GUIDE.md`: steps for publishing the public repository, deploying Streamlit, sharing the report and checking all links in incognito mode.

## How to run

The challenge data is not included. Place these files in `data/raw/`: `orders.csv`, `customers.csv`, `stores.csv`, `riders.csv`, `experiment_assignment.csv`, `cost_rider_by_hour.csv`, `cost_sheet.json`.

With Python 3.11 or 3.12 (Windows PowerShell):

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

Run all three notebooks from top to bottom in numerical order. Notebook 02 creates `dashboard_data.csv` and `store_night_costs.csv`; notebook 03 creates the updated experiment summary. Regenerate these outputs before deploying the dashboard. Then start the dashboard:

```powershell
streamlit run app.py
```

## Notes

- Customer IDs are hashed in the dashboard data.
- The four-week forecast is a simple recent-average baseline.
- Each enabled store-night receives its own ₹2,300 fixed cost. That cost is split only across orders from the same store on the same night. Store-nights with zero orders are kept in `store_night_costs.csv` and included in the total night contribution margin.
- The experiment comparison excludes shared fixed store costs at customer level; overall night-service profitability includes the full fixed cost separately.
