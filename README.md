# Marketing Analytics Intelligence Suite 📈

A full-stack Business Intelligence dashboard designed to optimize multi-channel ad spend. Built with **Python**, **Streamlit**, and **SQLite**.

## 🚀 Features
*   **Executive Dashboard**: Real-time tracking of ROAS (Return on Ad Spend), CPA, and Revenue.
*   **Budget Simulator**: Interactive scenario planning tool to predict revenue impact of budget reallocation.
*   **Efficiency Frontier Analysis**: Scatter plot visualization to identify high-performing vs. inefficient campaigns.
*   **SQL Inspector**: Built-in raw data explorer and SQL editor for ad-hoc analysis.

## 🛠️ Tech Stack
*   **Frontend**: Streamlit (Python)
*   **Backend**: SQLite (Data Warehouse)
*   **Visualization**: Plotly Express
*   **Data Processing**: Pandas

## 📦 Run locally

These commands use Git and Python 3.12. If your system uses `python3`, substitute it for `python` when creating the virtual environment. Clone the project, then run the remaining commands from the repository root.

```bash
git clone https://github.com/christianortel/marketing-analytics-suite.git
cd marketing-analytics-suite
python -m venv venv
```

Activate the environment with `.\venv\Scripts\Activate.ps1` in Windows PowerShell or `source venv/bin/activate` on macOS and Linux.

```bash
python -m pip install -r requirements.txt
python data_gen.py
python -m streamlit run app.py
```

Open the local URL that Streamlit prints. The generator creates 630 sample rows for seven campaigns across 90 days. Running it again replaces `marketing_data_raw.csv` and the `marketing_performance` table in `marketing.db` with new random data.

## Test the sample data

With the virtual environment active, run the regression tests from the repository root.

```bash
python -m unittest discover -s tests -v
```

The tests run the generator twice in a temporary directory. They check that every campaign appears once per day, the CSV and SQLite records match, conversions stay within the click and impression counts, and rerunning the generator replaces stale data. Your dashboard files stay untouched.

## 📊 Try the dashboard

- In **SQL Inspector**, run this query to check the sample data. Expect 630 rows, 7 campaigns and 90 days.

  ```sql
  SELECT COUNT(*) AS total_rows,
         COUNT(DISTINCT campaign_id) AS campaigns,
         COUNT(DISTINCT date) AS days
  FROM marketing_performance;
  ```

- In **Budget Allocator**, keep all channels selected. Raise Google Search from $15,000 to $20,000 and lower Facebook Ads from $10,000 to $5,000. The total stays at $30,000 with TikTok Ads at $5,000. Check the change in projected revenue against the baseline. The result depends on the generated data.

---
*Built by Christian R Ortel for the Lead Data Analyst Application.*
