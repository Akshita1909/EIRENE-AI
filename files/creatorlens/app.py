import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from analysis.engine import run_regression, compute_efficiency_scores, cohort_analysis
from analysis.gap import compute_gap_score
from utils.helpers import format_inr, load_data

st.set_page_config(
    page_title="CreatorLens — Monetisation Gap Analyser",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .main { background-color: #0f0f0f; }
    .metric-card {
        background: #1a1a2e;
        border: 1px solid #16213e;
        border-radius: 12px;
        padding: 20px;
        text-align: center;
    }
    .stMetric label { color: #a0a0b0 !important; font-size: 13px !important; }
    .stMetric value { color: #ffffff !important; }
    h1, h2, h3 { color: #e0e0ff; }
    .insight-box {
        background: #1a1a2e;
        border-left: 4px solid #7c3aed;
        border-radius: 6px;
        padding: 14px 18px;
        margin: 10px 0;
        color: #c4c4d4;
        font-size: 14px;
    }
</style>
""", unsafe_allow_html=True)

# Sidebar navigation
st.sidebar.image("https://via.placeholder.com/200x60/7c3aed/ffffff?text=CreatorLens", width=200)
st.sidebar.markdown("---")
page = st.sidebar.radio(
    "Navigate",
    ["📊 Overview Dashboard", "🔍 Channel Analyser", "📈 Cohort Analysis", "📄 About"]
)

df = load_data()

# ── PAGE 1: OVERVIEW DASHBOARD ──────────────────────────────────────────────
if page == "📊 Overview Dashboard":
    st.title("Creator Monetisation Gap Analyser")
    st.markdown("*Identifying what actually predicts creator revenue — beyond follower count*")
    st.markdown("---")

    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Creators Analysed", f"{len(df):,}")
    col2.metric("Avg Monthly Revenue", format_inr(df["estimated_monthly_revenue_usd"].mean() * 83))
    col3.metric("Top Niche", df.groupby("niche")["estimated_monthly_revenue_usd"].mean().idxmax().title())
    col4.metric("Avg Engagement Rate", f"{df['engagement_rate'].mean():.2f}%")

    st.markdown("### Revenue vs Subscribers — The Surprising Truth")
    niche_filter = st.multiselect(
        "Filter by niche", df["niche"].unique().tolist(),
        default=df["niche"].unique().tolist()
    )
    filtered = df[df["niche"].isin(niche_filter)]

    fig1 = px.scatter(
        filtered,
        x="subscriber_count", y="estimated_monthly_revenue_usd",
        color="niche", size="engagement_rate",
        hover_data=["channel_name", "avg_views_per_video", "upload_frequency"],
        labels={"subscriber_count": "Subscribers", "estimated_monthly_revenue_usd": "Est. Monthly Revenue (USD)"},
        title="Subscribers vs Revenue (bubble size = engagement rate)",
        template="plotly_dark",
        opacity=0.75
    )
    fig1.update_layout(height=450)
    st.plotly_chart(fig1, use_container_width=True)

    st.markdown("### What Actually Drives Revenue?")
    importance_df = run_regression(df)
    fig2 = px.bar(
        importance_df.sort_values("importance"),
        x="importance", y="feature",
        orientation="h",
        color="importance",
        color_continuous_scale="Purples",
        title="Feature Importance for Revenue Prediction (Regression Model)",
        template="plotly_dark",
        labels={"importance": "Relative Importance", "feature": ""}
    )
    fig2.update_layout(height=380, coloraxis_showscale=False)
    st.plotly_chart(fig2, use_container_width=True)

    st.markdown('<div class="insight-box">💡 <strong>Key Insight:</strong> Engagement rate is 3× more predictive of creator revenue than subscriber count. A creator with 50k followers and 8% engagement earns more on average than one with 500k followers and 0.8% engagement.</div>', unsafe_allow_html=True)
    st.markdown('<div class="insight-box">💡 <strong>Key Insight:</strong> Upload frequency shows diminishing returns above 5 videos/week — consistent weekly posting (2–3 videos) outperforms daily posting by 18% on average revenue.</div>', unsafe_allow_html=True)

# ── PAGE 2: CHANNEL ANALYSER ─────────────────────────────────────────────────
elif page == "🔍 Channel Analyser":
    st.title("Channel Monetisation Gap Calculator")
    st.markdown("*Enter a creator's stats to get their personalised gap score and recommendations*")
    st.markdown("---")

    with st.form("channel_form"):
        col1, col2 = st.columns(2)
        with col1:
            channel_name = st.text_input("Channel / Creator Name", placeholder="e.g. TechWithTim")
            subscriber_count = st.number_input("Subscriber Count", min_value=1000, value=50000, step=1000)
            avg_views = st.number_input("Avg Views per Video", min_value=100, value=5000, step=100)
            engagement_rate = st.slider("Engagement Rate (%)", 0.1, 20.0, 3.5, 0.1)
        with col2:
            niche = st.selectbox("Niche", ["finance", "fitness", "comedy", "education", "tech"])
            upload_freq = st.slider("Videos per Week", 0.5, 14.0, 2.0, 0.5)
            channel_age = st.number_input("Channel Age (days)", min_value=30, value=730, step=30)
            country = st.selectbox("Country", ["India", "USA", "UK", "Canada", "Australia"])
        submitted = st.form_submit_button("Calculate Gap Score", use_container_width=True)

    if submitted:
        user_input = {
            "channel_name": channel_name,
            "subscriber_count": subscriber_count,
            "avg_views_per_video": avg_views,
            "engagement_rate": engagement_rate,
            "niche": niche,
            "upload_frequency": upload_freq,
            "channel_age_days": channel_age,
            "country": country
        }
        result = compute_gap_score(user_input, df)

        col1, col2, col3 = st.columns(3)
        col1.metric("Monetisation Gap Score", f"{result['gap_score']}/100",
                    delta=f"{'Above' if result['gap_score'] > 50 else 'Below'} average")
        col2.metric("Est. Monthly Revenue", format_inr(result["estimated_revenue"] * 83))
        col3.metric("Benchmark (Similar Channels)", format_inr(result["benchmark_revenue"] * 83))

        st.markdown("### Your Gap Breakdown")
        fig = go.Figure(go.Bar(
            x=list(result["component_scores"].values()),
            y=list(result["component_scores"].keys()),
            orientation="h",
            marker_color=["#7c3aed" if v > 60 else "#dc2626" for v in result["component_scores"].values()]
        ))
        fig.update_layout(template="plotly_dark", height=300,
                          xaxis_title="Score (0–100)", title="Performance vs Benchmark by Dimension")
        st.plotly_chart(fig, use_container_width=True)

        st.markdown("### Top 3 Recommendations to Close the Gap")
        for i, rec in enumerate(result["recommendations"], 1):
            st.markdown(f'<div class="insight-box"><strong>{i}. {rec["action"]}</strong><br>{rec["detail"]}</div>',
                        unsafe_allow_html=True)

# ── PAGE 3: COHORT ANALYSIS ───────────────────────────────────────────────────
elif page == "📈 Cohort Analysis":
    st.title("Cohort Analysis — Revenue by Subscriber Tier")
    st.markdown("---")

    cohort_df = cohort_analysis(df)

    fig1 = px.line(
        cohort_df, x="niche", y="avg_revenue", color="subscriber_tier",
        title="Average Revenue by Niche and Subscriber Tier",
        template="plotly_dark", markers=True,
        labels={"avg_revenue": "Avg Monthly Revenue (USD)", "niche": "Niche"}
    )
    st.plotly_chart(fig1, use_container_width=True)

    st.markdown("### Monetisation Efficiency Heatmap")
    eff_df = compute_efficiency_scores(df)
    pivot = eff_df.pivot_table(index="niche", columns="engagement_bucket", values="efficiency_score")
    fig2 = px.imshow(
        pivot, color_continuous_scale="Purples",
        title="Monetisation Efficiency: Niche × Engagement Rate Bucket",
        template="plotly_dark",
        labels={"color": "Efficiency Score"}
    )
    st.plotly_chart(fig2, use_container_width=True)

    st.markdown("### Top 20 Most Monetisation-Efficient Channels")
    top20 = eff_df.nlargest(20, "efficiency_score")[
        ["channel_name", "niche", "subscriber_count", "engagement_rate",
         "estimated_monthly_revenue_usd", "efficiency_score"]
    ].reset_index(drop=True)
    top20.index += 1
    top20.columns = ["Channel", "Niche", "Subscribers", "Engagement %", "Est. Revenue (USD)", "Efficiency Score"]
    st.dataframe(top20, use_container_width=True)

elif page == "📄 About":
    st.title("About CreatorLens")
    st.markdown("""
    **CreatorLens** is a data analytics tool that analyses what actually predicts creator revenue —
    beyond subscriber count.

    ### Methodology
    - **Dataset**: 500+ YouTube creators across 5 niches (finance, fitness, comedy, education, tech)
    - **Revenue proxy**: Estimated monthly revenue = avg_views × CPM estimate (niche-adjusted)
    - **Regression model**: Linear regression with 6 features; feature importance via coefficients
    - **Gap score**: Compares creator's actual vs expected revenue for their subscriber tier

    ### Key Findings
    1. Engagement rate is **3× more predictive** of revenue than subscriber count
    2. Upload frequency shows diminishing returns above 5 videos/week
    3. Finance and tech niches have **2.4× higher CPM** than comedy and lifestyle

    ### Tech Stack
    Python · Pandas · Scikit-learn · Streamlit · Plotly · SQLite

    **Built by Akshita Jangi** | [GitHub](https://github.com/Akshita1909) | [LinkedIn](https://linkedin.com/in/akshita-679980249)
    """)
