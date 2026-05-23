import pandas as pd
import numpy as np


CPM_BY_NICHE = {
    "finance": 12.0,
    "tech": 10.0,
    "education": 7.5,
    "fitness": 5.0,
    "comedy": 4.0,
}

RECOMMENDATIONS_BANK = {
    "engagement_rate": {
        "action": "Improve Engagement Rate",
        "detail": "Your engagement rate is below the benchmark for your niche. Focus on stronger CTAs, "
                  "reply to every comment in first 24 hours, and use community posts between uploads. "
                  "Creators in your tier with 5%+ engagement earn 2.3× more on average."
    },
    "upload_frequency": {
        "action": "Optimise Upload Frequency",
        "detail": "Your upload frequency is outside the sweet spot (2–4 videos/week) for your subscriber "
                  "tier. Consistent weekly uploads outperform both irregular and daily posting by 18% "
                  "on average revenue. Consider a fixed weekly schedule."
    },
    "avg_views_per_video": {
        "action": "Increase Video View Velocity",
        "detail": "Your avg views/video is low relative to your subscriber base — a signal of weak "
                  "thumbnails or titles. A/B test your thumbnails: high-contrast, face + text combos "
                  "improve CTR by 30–50% on average."
    },
    "niche_switch": {
        "action": "Consider Niche Monetisation Pivot",
        "detail": "Finance and tech niches command CPMs 2–3× higher than your current niche. "
                  "Even partial pivots (e.g. adding finance tips to a lifestyle channel) can "
                  "significantly raise effective CPM without losing your current audience."
    },
    "channel_age": {
        "action": "Build Consistency Over Time",
        "detail": "Channels in your subscriber tier with 2+ years of consistent posting earn 40% more "
                  "on average, due to algorithm trust signals and stronger brand partnerships. "
                  "Stick to your schedule — the compound effect is real."
    }
}


def compute_gap_score(user_input: dict, df: pd.DataFrame) -> dict:
    """
    Compare user's channel stats to benchmark (similar niche + subscriber tier).
    Returns gap score, estimated revenue, and top 3 recommendations.
    """
    niche = user_input["niche"]
    subs = user_input["subscriber_count"]
    engagement = user_input["engagement_rate"]
    avg_views = user_input["avg_views_per_video"]
    upload_freq = user_input["upload_frequency"]
    channel_age = user_input["channel_age_days"]

    # Estimate revenue
    cpm = CPM_BY_NICHE.get(niche, 5.0)
    estimated_revenue = (avg_views * cpm / 1000) * upload_freq * 4  # monthly

    # Benchmark: similar channels (same niche, ±50% subscriber range)
    similar = df[
        (df["niche"] == niche) &
        (df["subscriber_count"].between(subs * 0.5, subs * 1.5))
    ]
    if len(similar) < 5:
        similar = df[df["niche"] == niche]

    benchmark_revenue = similar["estimated_monthly_revenue_usd"].mean() if len(similar) > 0 else estimated_revenue

    # Component scores (0–100)
    eng_score = min(100, (engagement / similar["engagement_rate"].mean()) * 50) if len(similar) > 0 else 50
    views_score = min(100, (avg_views / similar["avg_views_per_video"].mean()) * 50) if len(similar) > 0 else 50
    freq_score = 100 - abs(upload_freq - 3) * 15  # sweet spot = 3/week
    freq_score = max(0, min(100, freq_score))
    age_score = min(100, (channel_age / 730) * 100)  # 2 years = full score
    niche_score = (CPM_BY_NICHE.get(niche, 5.0) / max(CPM_BY_NICHE.values())) * 100

    component_scores = {
        "Engagement Rate": round(eng_score, 1),
        "View Velocity": round(views_score, 1),
        "Upload Frequency": round(freq_score, 1),
        "Channel Maturity": round(age_score, 1),
        "Niche CPM Value": round(niche_score, 1),
    }

    gap_score = round(np.mean(list(component_scores.values())), 1)

    # Identify weakest 3 components → recommendations
    weakest = sorted(component_scores.items(), key=lambda x: x[1])[:3]
    score_to_key = {
        "Engagement Rate": "engagement_rate",
        "View Velocity": "avg_views_per_video",
        "Upload Frequency": "upload_frequency",
        "Channel Maturity": "channel_age",
        "Niche CPM Value": "niche_switch",
    }
    recommendations = [RECOMMENDATIONS_BANK[score_to_key[k]] for k, _ in weakest]

    return {
        "gap_score": gap_score,
        "estimated_revenue": estimated_revenue,
        "benchmark_revenue": benchmark_revenue,
        "component_scores": component_scores,
        "recommendations": recommendations,
    }
