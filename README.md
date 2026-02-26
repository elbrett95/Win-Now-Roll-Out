# Win Now — Site Operations Dashboard

Real-time manufacturing performance dashboard for daily direction-setting meetings.

## Quick Start

```bash
pip install -r requirements.txt
streamlit run app.py
```

Open `http://localhost:8501` in your browser.

## How It Works

1. Plant team fills in the **Daily Data** tab in the Excel template (`data/Win_Now_Daily_Input_Template.xlsx`)
2. Upload the file to the dashboard via the file upload widget
3. Dashboard auto-calculates all KPIs, variances, and RAG status

## KPI Areas

- **Safety** — Near misses & recordable incidents (Velocity)
- **Orders vs. Budget** — Order count vs. plan (PANDA)
- **Sales vs. Budget** — Revenue vs. plan (PANDA)
- **Inventory** — Build vs. anticipated (Supply Chain BI)
- **Material Variance** — Price + usage variance (WOV)
- **Direct Labor** — Rate + efficiency variance (ERP/Payroll)
- **Fixed Overhead** — Absorption rate (WOV)
- **Variable Overhead** — Absorption rate (WOV)
- **Total Variance** — Sum of all variance buckets

## Deploy to Streamlit Cloud

1. Push this repo to GitHub
2. Go to [share.streamlit.io](https://share.streamlit.io)
3. Connect your GitHub account
4. Select this repo → Deploy
