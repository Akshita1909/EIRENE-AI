import pandas as pd
import numpy as np
from datetime import timedelta


def forecast_trend(trend_df: pd.DataFrame, periods: int = 7) -> pd.DataFrame:
    """
    Forecast interest score for next `periods` days.
    Uses Prophet if available, else falls back to linear extrapolation.
    """
    trend_df = trend_df.sort_values("date").copy()

    try:
        from prophet import Prophet
        prophet_df = trend_df[["date", "interest_score"]].rename(
            columns={"date": "ds", "interest_score": "y"}
        )
        prophet_df["ds"] = pd.to_datetime(prophet_df["ds"])
        model = Prophet(daily_seasonality=False, weekly_seasonality=True, yearly_seasonality=False)
        model.fit(prophet_df)
        future = model.make_future_dataframe(periods=periods)
        forecast = model.predict(future)
        result = forecast[["ds", "yhat", "yhat_lower", "yhat_upper"]].tail(periods)
        result = result.rename(columns={"ds": "date"})
        result["yhat"] = result["yhat"].clip(0, 100)
        result["yhat_lower"] = result["yhat_lower"].clip(0, 100)
        result["yhat_upper"] = result["yhat_upper"].clip(0, 100)
        return result

    except ImportError:
        # Fallback: linear extrapolation with noise
        last_date = pd.to_datetime(trend_df["date"].iloc[-1])
        last_score = trend_df["interest_score"].iloc[-1]
        slope = trend_df["momentum"].iloc[-1] if "momentum" in trend_df.columns else 0.0

        dates = [last_date + timedelta(days=i+1) for i in range(periods)]
        yhat = [max(0, min(100, last_score + slope * (i+1))) for i in range(periods)]
        yhat_lower = [max(0, y - 8) for y in yhat]
        yhat_upper = [min(100, y + 8) for y in yhat]

        return pd.DataFrame({
            "date": dates,
            "yhat": yhat,
            "yhat_lower": yhat_lower,
            "yhat_upper": yhat_upper,
        })
