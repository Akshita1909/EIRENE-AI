import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import StandardScaler
from utils.helpers import load_data


def run_regression(df: pd.DataFrame) -> pd.DataFrame:
    """Run linear regression and return feature importances."""
    features = [
        "subscriber_count", "engagement_rate", "avg_views_per_video",
        "upload_frequency", "channel_age_days", "video_count"
    ]
    feature_labels = {
        "subscriber_count": "Subscriber Count",
        "engagement_rate": "Engagement Rate",
        "avg_views_per_video": "Avg Views / Video",
        "upload_frequency": "Upload Frequency",
        "channel_age_days": "Channel Age",
        "video_count": "Total Videos"
    }
    X = df[features].fillna(0)
    y = df["estimated_monthly_revenue_usd"]

    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)

    model = LinearRegression()
    model.fit(X_scaled, y)

    importance_df = pd.DataFrame({
        "feature": [feature_labels[f] for f in features],
        "importance": np.abs(model.coef_)
    })
    # Normalize to 0–1
    importance_df["importance"] = importance_df["importance"] / importance_df["importance"].sum()
    return importance_df.sort_values("importance", ascending=False)


def compute_efficiency_scores(df: pd.DataFrame) -> pd.DataFrame:
    """Compute monetisation efficiency: actual / expected revenue for subscriber tier."""
    df = df.copy()
    df["subscriber_tier"] = pd.cut(
        df["subscriber_count"],
        bins=[0, 50_000, 500_000, 5_000_000, float("inf")],
        labels=["Nano (<50k)", "Micro (50k–500k)", "Mid (500k–5M)", "Macro (5M+)"]
    )
    tier_avg = df.groupby("subscriber_tier")["estimated_monthly_revenue_usd"].transform("mean")
    df["efficiency_score"] = (df["estimated_monthly_revenue_usd"] / tier_avg.replace(0, np.nan)) * 50
    df["efficiency_score"] = df["efficiency_score"].clip(0, 100).round(1)

    df["engagement_bucket"] = pd.cut(
        df["engagement_rate"],
        bins=[0, 2, 5, 10, 100],
        labels=["Low (<2%)", "Medium (2–5%)", "High (5–10%)", "Viral (10%+)"]
    )
    return df


def cohort_analysis(df: pd.DataFrame) -> pd.DataFrame:
    """Group by subscriber tier and niche, return avg revenue."""
    df = df.copy()
    df["subscriber_tier"] = pd.cut(
        df["subscriber_count"],
        bins=[0, 50_000, 500_000, 5_000_000, float("inf")],
        labels=["Nano (<50k)", "Micro (50k–500k)", "Mid (500k–5M)", "Macro (5M+)"]
    )
    cohort = (
        df.groupby(["niche", "subscriber_tier"])["estimated_monthly_revenue_usd"]
        .mean()
        .reset_index()
        .rename(columns={"estimated_monthly_revenue_usd": "avg_revenue"})
    )
    return cohort
