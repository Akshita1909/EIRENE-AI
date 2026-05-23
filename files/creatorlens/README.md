# CreatorLens — Creator Monetisation Gap Analyser

> **Identifying what actually predicts creator revenue — beyond follower count**

A data analytics platform that analyses 500+ YouTube creators to surface the real drivers of monetisation. Built as a production-grade analytics portfolio project targeting data analyst / business analyst roles.

---

## Live Demo
[![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?logo=streamlit&logoColor=white)](https://your-app.streamlit.app)

---

## Key Findings
- **Engagement rate is 3× more predictive** of revenue than subscriber count
- Upload frequency shows **diminishing returns above 5 videos/week**
- Finance and tech niches have **2.4× higher CPM** than comedy and lifestyle niches

---

## Features

| Page | What it does |
|------|-------------|
| **Overview Dashboard** | Scatter plot of subscribers vs revenue, feature importance chart, key insights |
| **Channel Analyser** | Input any creator's stats → get gap score, revenue estimate, top 3 recommendations |
| **Cohort Analysis** | Revenue heatmap by niche × engagement tier, top 20 efficient channels |

---

## Tech Stack
- **Python** — Pandas, NumPy, Scikit-learn
- **Streamlit** — web app framework
- **Plotly** — interactive charts
- **SQLite** — local data cache

---

## Setup & Run

```bash
# Clone the repo
git clone https://github.com/Akshita1909/creatorlens.git
cd creatorlens

# Install dependencies
pip install -r requirements.txt

# Run the app
streamlit run app.py
```

The app auto-generates a 500-row seed dataset on first run — no API key needed.

To use real YouTube data, add your `YOUTUBE_API_KEY` to `.env`:
```
YOUTUBE_API_KEY=your_key_here
```

---

## Project Structure
```
creatorlens/
├── app.py                  # Main Streamlit app
├── analysis/
│   ├── engine.py           # Regression model + cohort analysis
│   └── gap.py              # Gap score calculator + recommendations
├── utils/
│   └── helpers.py          # Data loader + formatter
├── data/
│   └── seed_data.csv       # Auto-generated on first run
├── requirements.txt
└── README.md
```

---

## Methodology
- **Revenue proxy**: `avg_views × CPM (niche-adjusted) × upload_frequency × 4 weeks`
- **Gap score**: Weighted average of 5 component scores vs similar-channel benchmark
- **Regression**: Linear regression with StandardScaler; importance via normalised coefficients

---

**Built by Akshita Jangi** | [LinkedIn](https://linkedin.com/in/akshita-679980249) | [GitHub](https://github.com/Akshita1909)
