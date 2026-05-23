import pandas as pd
import numpy as np
import os
import sqlite3

DATA_PATH = os.path.join(os.path.dirname(__file__), "..", "data", "seed_data.csv")
DB_PATH   = os.path.join(os.path.dirname(__file__), "..", "data", "cache.db")

CPM_BY_NICHE = {
    "finance": 12.0,
    "tech": 10.0,
    "education": 7.5,
    "fitness": 5.0,
    "comedy": 4.0,
}


def format_inr(amount: float) -> str:
    """Format number as Indian Rupee string."""
    if amount >= 1_00_000:
        return f"₹{amount/1_00_000:.1f}L"
    elif amount >= 1_000:
        return f"₹{amount/1_000:.1f}K"
    return f"₹{amount:.0f}"


def load_data() -> pd.DataFrame:
    """Load seed CSV; if missing, generate synthetic data."""
    if os.path.exists(DATA_PATH):
        df = pd.read_csv(DATA_PATH)
    else:
        df = _generate_seed_data()
        os.makedirs(os.path.dirname(DATA_PATH), exist_ok=True)
        df.to_csv(DATA_PATH, index=False)
    return df


def _generate_seed_data(n: int = 500) -> pd.DataFrame:
    """Generate realistic synthetic creator dataset."""
    np.random.seed(42)
    niches = ["finance", "fitness", "comedy", "education", "tech"]
    countries = ["India", "USA", "UK", "Canada", "Australia"]

    rows = []
    for i in range(n):
        niche = np.random.choice(niches, p=[0.2, 0.2, 0.2, 0.2, 0.2])
        subs = int(np.random.lognormal(mean=10.5, sigma=1.5))
        subs = max(1000, min(subs, 10_000_000))

        engagement = max(0.1, np.random.normal(loc=3.5, scale=2.0))
        upload_freq = max(0.25, np.random.normal(loc=2.5, scale=1.5))
        avg_views = int(subs * engagement / 100 * np.random.uniform(0.5, 3.0))
        channel_age = int(np.random.uniform(180, 2920))
        video_count = int(upload_freq * channel_age / 7)

        cpm = CPM_BY_NICHE[niche] * np.random.uniform(0.7, 1.3)
        monthly_revenue = (avg_views * cpm / 1000) * upload_freq * 4

        rows.append({
            "channel_name": f"Creator_{i+1}_{niche.title()}",
            "niche": niche,
            "country": np.random.choice(countries),
            "subscriber_count": subs,
            "engagement_rate": round(engagement, 2),
            "avg_views_per_video": avg_views,
            "upload_frequency": round(upload_freq, 1),
            "channel_age_days": channel_age,
            "video_count": video_count,
            "estimated_monthly_revenue_usd": round(monthly_revenue, 2),
        })

    return pd.DataFrame(rows)
