# Synent Task 7 - Time Series Analysis (Superstore Sales)

> `synent-task7-timeseriesanalysis-jaykansara`

## Problem Statement
Analyse time-based trends in business data — identify the sales trend over time, smooth it, and detect seasonality.

## Dataset
Sample - Superstore dataset (`Sample - Superstore.csv`) — orders with sales and order dates.
> Note: the app reads the CSV with `encoding="latin1"`.

## Approach
1. Load the data and parse Order Date into datetime
2. Aggregate sales by month
3. KPI cards: Total Sales, Months Analyzed, Average Monthly Sales
4. Monthly revenue trend (line chart)
5. Trend smoothing with a 3-month moving average
6. Seasonality analysis — average sales by calendar month
7. Yearly sales comparison and best-performing month

## Features
- Interactive Plotly charts (trend, moving average, seasonality, yearly)
- KPI summary cards
- Best-month highlight
- Monthly data preview + CSV download

## Technologies
Python, Pandas, Streamlit, Plotly

## Files in this repo
- `app.py` — the Streamlit dashboard
- `Sample - Superstore.csv` — the dataset
- `requirements.txt` — dependencies

## How to Run
```bash
pip install -r requirements.txt
streamlit run app.py
```

## How to Deploy (free)
Push this repo to GitHub, then go to https://share.streamlit.io, select the repo, set the main file to `app.py`, and deploy to get a public URL.

## Live App
[Add your Streamlit Community Cloud link here after deploying]

## Results
Clear visualisation of the monthly sales trend, the smoothed (moving-average) trend, seasonal patterns by month, and year-over-year performance.

---
*Submitted as part of the Synent Technologies Data Science Internship.*
