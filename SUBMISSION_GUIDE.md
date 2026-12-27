# Submission guide (read before publishing)

## What is already in this project

- **Notebook/repository content:** three Jupyter notebooks (`01_clean_data.ipynb`, `02_business_metrics_and_questions.ipynb`, `03_experiment_analysis.ipynb`), the Streamlit source (`app.py`), `requirements.txt`, output summaries, and report files.
- **Report:** `report/Zippto_Analysis_Report.md`, `report/Zippto_Executive_Report.html`, and `report/Zippto_Analysis_Report.pdf`. The PDF includes the business-question answers, query examples, experiment results, CFO memo and AI-judgment section.
- **Dashboard source:** `app.py` is present. It is not yet a live public dashboard. The generated runtime files must be recreated from the challenge data before deployment.
- **Public links:** this local project does not create a GitHub repository, a Streamlit public URL or a public report URL. You must publish those yourself and test them while signed out.

## Before you push to GitHub

1. Download and extract the original challenge dataset.
2. Put these files in `data/raw/`: `orders.csv`, `customers.csv`, `stores.csv`, `riders.csv`, `experiment_assignment.csv`, `cost_rider_by_hour.csv`, `cost_sheet.json`.
3. From the project root, install requirements and run notebooks 01, 02 and 03 from top to bottom.
4. Confirm that these generated files exist in `outputs/`: `dashboard_data.csv`, `store_night_costs.csv`, and `experiment_summary.csv`. Notebook 02 also refreshes the answer and margin summaries. Do not deploy the dashboard without these files.
5. Run the dashboard locally from the project root: `streamlit run app.py`.
6. Check the report/PDF against the freshly regenerated notebook outputs. The fixed-cost allocation was changed to store-night-level; all outputs should be regenerated before submitting.

The raw dataset is excluded from Git by `.gitignore`. Do not upload the raw challenge data unless the competition explicitly permits it. The dashboard outputs are allowed by the project's `.gitignore` exceptions and are needed by the hosted app.

## Create the public GitHub repository

1. On GitHub, choose **New repository**.
2. Name it something like `zippto-night-owl-analysis` and set visibility to **Public**. Create a new repository after the challenge unlock date.
3. Extract this ZIP. Upload the **contents of `Zippto_Night_Owl_Submission`** into the repository root, not the ZIP file itself and not an extra enclosing folder.
4. Confirm the repository root contains `app.py`, `requirements.txt`, `notebooks/`, `outputs/`, and `report/`.
5. If using Git locally, run these commands from the project root after creating the empty GitHub repository:

```bash
git init
git add .
git commit -m "Submit Zippto Night Owl analysis"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/zippto-night-owl-analysis.git
git push -u origin main
```

Replace `YOUR_USERNAME` and the repository name with your own. Check the repository page in a private/incognito browser window to confirm that it is public.

## Deploy the live Streamlit dashboard

1. Sign in to Streamlit Community Cloud with GitHub.
2. Choose **Create app**.
3. Select your public repository, branch `main`, and entrypoint `app.py` (assuming you uploaded the project contents into the repository root).
4. Deploy and copy the generated `https://....streamlit.app` URL.
5. Open the URL in an incognito/private window without signing in. It must load the dashboard directly.
6. Test City, Hour band, Hour, Week, Experiment group and Night/Day filters. Test the tabs and city drill-down. Confirm no missing-file or stale-data warning appears.

## Public report link

After the repository is public, use this report URL (replace the placeholders):

`https://github.com/YOUR_USERNAME/zippto-night-owl-analysis/blob/main/report/Zippto_Analysis_Report.pdf`

Open that exact URL in an incognito window. It should display or download the PDF without asking for repository access.

## Three-line description (paste into the submission form)

Built an end-to-end analysis of Zippto's midnight–4 AM launch using Python, pandas and Jupyter, with data-quality checks and unit economics by city and hour band.
Evaluated the free-delivery experiment using customer-level assignment, conversion, order frequency, AOV, contribution margin, confidence intervals and weekly trends.
Created a Streamlit dashboard with interactive filters and drill-down, plus a report answering all 12 business questions with a CFO recommendation, risks and AI-judgment notes.

## Final incognito checklist

- [ ] GitHub repository opens without login and is Public.
- [ ] Repository was created after the challenge unlock date.
- [ ] All three notebooks and required output CSVs are present.
- [ ] Streamlit dashboard opens without login.
- [ ] Dashboard filters, tabs and drill-down work.
- [ ] PDF report opens without login and includes the one-page CFO memo.
- [ ] Report results match the freshly executed notebooks.
- [ ] Three-line project description is entered in the submission form.
- [ ] All three links are pasted into the submission form and checked before final submission.
