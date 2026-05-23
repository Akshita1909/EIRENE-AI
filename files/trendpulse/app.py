import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime, timedelta
from ml.forecaster import forecast_trend
from ml.classifier import classify_trend
from utils.helpers import load_trend_history, format_date, get_niche_list

st.set_page_config(
    page_title="TrendPulse — Demand & Trend Forecaster",
    page_icon="📈",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>
    .main { background-color: #0a0a0f; }
    .badge-emerging { background:#064e3b; color:#6ee7b7; padding:3px 10px; border-radius:99px; font-size:12px; font-weight:600; }
    .badge-rising   { background:#1e3a5f; color:#93c5fd; padding:3px 10px; border-radius:99px; font-size:12px; font-weight:600; }
    .badge-peaking  { background:#78350f; color:#fcd34d; padding:3px 10px; border-radius:99px; font-size:12px; font-weight:600; }
    .badge-fading   { background:#3b0a0a; color:#fca5a5; padding:3px 10px; border-radius:99px; font-size:12px; font-weight:600; }
    .insight-box { background:#1a1a2e; border-left:4px solid #3b82f6; border-radius:6px; padding:14px 18px; margin:8px 0; color:#c4c4d4; font-size:14px; }
    h1,h2,h3 { color:#e0e0ff; }
</style>
""", unsafe_allow_html=True)

st.sidebar.image("https://via.placeholder.com/200x60/3b82f6/ffffff?text=TrendPulse", width=200)
st.sidebar.markdown("---")
page = st.sidebar.radio("Navigate", [
    "🔥 Live Trend Dashboard",
    "📊 Trend Detail & Forecast",
    "📅 Content Calendar",
    "🎯 Backtest Accuracy",
    "📄 About"
])

df = load_trend_history()

STATUS_COLORS = {
    "Emerging": "#6ee7b7",
    "Rising": "#93c5fd",
    "Peaking": "#fcd34d",
    "Fading": "#fca5a5"
}

# ── PAGE 1: LIVE DASHBOARD ────────────────────────────────────────────────────
if page == "🔥 Live Trend Dashboard":
    st.title("TrendPulse — Demand & Trend Forecaster")
    st.markdown("*Real-time trend velocity tracking for content creators and business analysts*")
    st.markdown("---")

    latest = df.sort_values("date").groupby("keyword").last().reset_index()
    latest["status"] = latest.apply(
        lambda r: classify_trend(r["velocity"], r["momentum"], r["interest_score"]), axis=1
    )

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("🌱 Emerging", len(latest[latest["status"] == "Emerging"]))
    c2.metric("📈 Rising",   len(latest[latest["status"] == "Rising"]))
    c3.metric("🔝 Peaking",  len(latest[latest["status"] == "Peaking"]))
    c4.metric("📉 Fading",   len(latest[latest["status"] == "Fading"]))

    st.markdown("### Trend Leaderboard")
    niche_sel = st.multiselect("Filter by niche", get_niche_list(df), default=get_niche_list(df))
    filtered = latest[latest["niche"].isin(niche_sel)].sort_values("velocity", ascending=False)

    for _, row in filtered.head(20).iterrows():
        badge_class = f"badge-{row['status'].lower()}"
        col1, col2, col3, col4, col5 = st.columns([3, 1.5, 1.2, 1.2, 1.5])
        col1.markdown(f"**{row['keyword']}**")
        col2.markdown(f'<span class="{badge_class}">{row["status"]}</span>', unsafe_allow_html=True)
        col3.metric("Velocity", f"{row['velocity']:+.2f}")
        col4.metric("Interest", f"{row['interest_score']:.0f}/100")
        col5.markdown(f"`{row['niche']}`")

    st.markdown("### Interest Score Distribution by Niche")
    fig = px.box(
        df.merge(latest[["keyword","status"]], on="keyword"),
        x="niche", y="interest_score", color="status",
        color_discrete_map=STATUS_COLORS,
        template="plotly_dark",
        title="Interest Score Distribution (last 30 days)"
    )
    st.plotly_chart(fig, use_container_width=True)

# ── PAGE 2: TREND DETAIL ──────────────────────────────────────────────────────
elif page == "📊 Trend Detail & Forecast":
    st.title("Trend Detail & 7-Day Forecast")
    keywords = df["keyword"].unique().tolist()
    selected = st.selectbox("Select a trend / keyword", keywords)

    trend_df = df[df["keyword"] == selected].sort_values("date")
    status = classify_trend(
        trend_df["velocity"].iloc[-1],
        trend_df["momentum"].iloc[-1],
        trend_df["interest_score"].iloc[-1]
    )

    col1, col2, col3 = st.columns(3)
    col1.metric("Current Status", status)
    col2.metric("Velocity (24h)", f"{trend_df['velocity'].iloc[-1]:+.2f}")
    col3.metric("Interest Score", f"{trend_df['interest_score'].iloc[-1]:.0f}/100")

    forecast_df = forecast_trend(trend_df)

    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=trend_df["date"], y=trend_df["interest_score"],
        mode="lines+markers", name="Historical", line=dict(color="#3b82f6", width=2)
    ))
    fig.add_trace(go.Scatter(
        x=forecast_df["date"], y=forecast_df["yhat"],
        mode="lines", name="Forecast", line=dict(color="#f59e0b", width=2, dash="dash")
    ))
    fig.add_traces([
        go.Scatter(x=forecast_df["date"], y=forecast_df["yhat_upper"],
                   fill=None, mode="lines", line_color="rgba(245,158,11,0)", showlegend=False),
        go.Scatter(x=forecast_df["date"], y=forecast_df["yhat_lower"],
                   fill="tonexty", mode="lines", line_color="rgba(245,158,11,0)",
                   fillcolor="rgba(245,158,11,0.15)", name="Confidence Interval")
    ])
    fig.update_layout(
        template="plotly_dark", height=420,
        title=f'Interest Score + 7-Day Forecast: "{selected}"',
        xaxis_title="Date", yaxis_title="Interest Score (0–100)"
    )
    st.plotly_chart(fig, use_container_width=True)

    st.markdown("### Velocity Chart — Accelerating or Decelerating?")
    fig2 = px.bar(
        trend_df.tail(14), x="date", y="velocity",
        color="velocity", color_continuous_scale=["#dc2626", "#6ee7b7"],
        template="plotly_dark", title="Daily Velocity (last 14 days)"
    )
    st.plotly_chart(fig2, use_container_width=True)

    st.markdown("### Content Angle Suggestions")
    angles = {
        "Emerging": ["Be first: 'I tried [trend] before everyone else'", "Explainer: 'What is [trend] and why it matters'", "Prediction: 'Why [trend] will be huge in 2025'"],
        "Rising":   ["How-to: 'How to use [trend] right now'", "Comparison: '[Trend] vs old way — which is better?'", "Story: 'How [trend] changed my workflow'"],
        "Peaking":  ["Compilation: 'Best [trend] examples of 2025'", "Deep-dive: 'The complete guide to [trend]'", "Reaction: 'Everyone is talking about [trend]'"],
        "Fading":   ["Retrospective: 'What [trend] got right and wrong'", "What's next: '[Trend] is dying — here's what replaces it'", "Avoid: High competition, low growth window"],
    }
    for angle in angles.get(status, []):
        st.markdown(f'<div class="insight-box">💡 {angle}</div>', unsafe_allow_html=True)

# ── PAGE 3: CONTENT CALENDAR ──────────────────────────────────────────────────
elif page == "📅 Content Calendar":
    st.title("14-Day Content Calendar")
    st.markdown("*Based on predicted trend peaks — optimal posting windows for your niche*")

    niche = st.selectbox("Your niche", get_niche_list(df))
    niche_df = df[df["niche"] == niche]
    latest = niche_df.sort_values("date").groupby("keyword").last().reset_index()
    latest["status"] = latest.apply(
        lambda r: classify_trend(r["velocity"], r["momentum"], r["interest_score"]), axis=1
    )
    emerging = latest[latest["status"].isin(["Emerging", "Rising"])].nlargest(6, "velocity")

    st.markdown(f"### Top trends to post about this week in **{niche.title()}**")
    for i, (_, row) in enumerate(emerging.iterrows(), 1):
        peak_days = max(1, int(10 - row["velocity"] * 5))
        peak_date = datetime.today() + timedelta(days=peak_days)
        col1, col2, col3 = st.columns([3, 2, 2])
        col1.markdown(f"**{i}. {row['keyword']}**")
        col2.markdown(f"📅 Post by: `{format_date(peak_date)}`")
        col3.markdown(f"Status: `{row['status']}`")

    st.markdown("### Trend Heatmap — Days × Keywords")
    pivot_data = niche_df[niche_df["keyword"].isin(emerging["keyword"].tolist())]
    pivot = pivot_data.pivot_table(index="keyword", columns="date", values="interest_score")
    pivot = pivot[sorted(pivot.columns)[-14:]]
    fig = px.imshow(
        pivot, color_continuous_scale="Blues",
        template="plotly_dark",
        title="Interest Score Heatmap (last 14 days)",
        labels={"color": "Interest"}
    )
    fig.update_layout(height=350)
    st.plotly_chart(fig, use_container_width=True)

# ── PAGE 4: BACKTEST ──────────────────────────────────────────────────────────
elif page == "🎯 Backtest Accuracy":
    st.title("Model Backtest — Prediction vs Actual")
    st.markdown("*How well did TrendPulse predict peaks in the last 30 days?*")

    backtest_data = []
    keywords = df["keyword"].unique()[:10]
    for kw in keywords:
        kw_df = df[df["keyword"] == kw].sort_values("date")
        if len(kw_df) < 10:
            continue
        train = kw_df.iloc[:-7]
        test  = kw_df.iloc[-7:]
        forecast = forecast_trend(train)
        actual_peak = test["interest_score"].max()
        predicted_peak = forecast["yhat"].max()
        error = abs(actual_peak - predicted_peak)
        backtest_data.append({
            "Keyword": kw,
            "Niche": kw_df["niche"].iloc[0],
            "Predicted Peak": round(predicted_peak, 1),
            "Actual Peak": round(actual_peak, 1),
            "Abs Error": round(error, 1),
            "Within 10%": "✅" if error / max(actual_peak, 1) < 0.10 else "❌"
        })

    bt_df = pd.DataFrame(backtest_data)
    accuracy = (bt_df["Within 10%"] == "✅").mean() * 100

    st.metric("Predictions within 10% of actual", f"{accuracy:.0f}%")
    st.dataframe(bt_df, use_container_width=True)

    fig = px.scatter(
        bt_df, x="Actual Peak", y="Predicted Peak", color="Niche",
        template="plotly_dark", title="Predicted vs Actual Peak Interest Score"
    )
    fig.add_shape(type="line", x0=0, x1=100, y0=0, y1=100,
                  line=dict(color="white", dash="dash"))
    st.plotly_chart(fig, use_container_width=True)

elif page == "📄 About":
    st.title("About TrendPulse")
    st.markdown("""
    **TrendPulse** is a demand forecasting and trend intelligence platform that predicts which content
    trends are rising vs peaking — so creators and analysts can act before the window closes.

    ### How It Works
    1. **Data collection**: Simulates Google Trends-style interest scores for 50 keywords across 5 niches over 30 days
    2. **Velocity**: `(today_score - yesterday_score) / yesterday_score`
    3. **Momentum**: 7-day linear regression slope
    4. **Classification**: Rule-based on velocity + momentum + interest thresholds
    5. **Forecasting**: Prophet time-series model with 7-day forward prediction + confidence intervals

    ### Classification Rules
    | Status | Velocity | Momentum | Interest |
    |--------|----------|----------|---------|
    | Emerging | > 0.30 | > 0 | < 50 |
    | Rising | > 0.10 | > 0 | 50–80 |
    | Peaking | < 0.05 | any | > 80 |
    | Fading | < 0 | < 0 | any |

    ### Tech Stack
    Python · Prophet · Pandas · Streamlit · Plotly

    **Built by Akshita Jangi** | [GitHub](https://github.com/Akshita1909) | [LinkedIn](https://linkedin.com/in/akshita-679980249)
    """)
