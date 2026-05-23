import pandas as pd
import numpy as np
import os
from datetime import datetime, timedelta

DATA_PATH = os.path.join(os.path.dirname(__file__), "..", "data", "seed_history.csv")

KEYWORDS_BY_NICHE = {
    "bollywood": ["Shah Rukh Khan", "Jawan movie", "Bollywood dance", "Hindi songs 2025", "OTT releases", "Bollywood comedy"],
    "cricket":   ["IPL 2025", "Virat Kohli", "T20 World Cup", "CSK", "Cricket highlights", "Fantasy cricket"],
    "tech":      ["AI tools", "ChatGPT", "iPhone 17", "Python tutorial", "Prompt engineering", "Open source AI"],
    "food":      ["Street food India", "Biryani recipe", "Healthy breakfast", "Mumbai food", "South Indian food", "Viral recipes"],
    "fitness":   ["Home workout", "Yoga for beginners", "Weight loss diet", "Gym motivation", "Protein foods", "HIIT workout"],
}


def load_trend_history() -> pd.DataFrame:
    if os.path.exists(DATA_PATH):
        df = pd.read_csv(DATA_PATH, parse_dates=["date"])
        return df
    df = _generate_seed_history()
    os.makedirs(os.path.dirname(DATA_PATH), exist_ok=True)
    df.to_csv(DATA_PATH, index=False)
    return df


def _generate_seed_history(days: int = 30) -> pd.DataFrame:
    np.random.seed(7)
    rows = []
    end_date = datetime.today()
    dates = [end_date - timedelta(days=i) for i in range(days - 1, -1, -1)]

    for niche, keywords in KEYWORDS_BY_NICHE.items():
        for keyword in keywords:
            # Each keyword gets a random trajectory
            pattern = np.random.choice(["rising", "peaking", "fading", "emerging", "stable"])
            base = np.random.uniform(20, 60)
            scores = []

            for i, _ in enumerate(dates):
                if pattern == "rising":
                    score = base + i * np.random.uniform(0.8, 2.0) + np.random.normal(0, 2)
                elif pattern == "peaking":
                    score = base + (days/2 - abs(i - days/2)) * 2 + np.random.normal(0, 2)
                elif pattern == "fading":
                    score = base - i * np.random.uniform(0.5, 1.5) + np.random.normal(0, 2)
                elif pattern == "emerging":
                    score = base + (i ** 1.5) * 0.15 + np.random.normal(0, 2)
                else:
                    score = base + np.random.normal(0, 4)
                scores.append(max(0, min(100, score)))

            for i, (date, score) in enumerate(zip(dates, scores)):
                prev = scores[i-1] if i > 0 else score
                velocity = (score - prev) / max(prev, 1)
                momentum = np.polyfit(range(min(7, i+1)), scores[max(0,i-6):i+1], 1)[0] if i >= 1 else 0.0
                rows.append({
                    "keyword": keyword,
                    "niche": niche,
                    "date": date.date(),
                    "interest_score": round(score, 2),
                    "velocity": round(velocity, 4),
                    "momentum": round(momentum, 4),
                })

    return pd.DataFrame(rows)


def get_niche_list(df: pd.DataFrame) -> list:
    return sorted(df["niche"].unique().tolist())


def format_date(dt) -> str:
    return dt.strftime("%d %b %Y")
