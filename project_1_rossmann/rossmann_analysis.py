"""
Rossmann quick EDA + baseline forecasting

This script does the following (minimal, well-commented steps):
1. Load `train.csv` from the cloned `time-series-prophet` repo.
2. Aggregate sales by date (daily total sales) and save `sample_daily_sales.csv`.
3. Fit a simple Prophet model (if installed) or a SARIMAX baseline as fallback.
4. Produce a forecast for the next 30 days, compute basic MAE/RMSE on a simple holdout
   (last 30 days of historical data), and save a plot `rossmann_forecast.png`.

This is intentionally lightweight so your teammates can read the comments and run it
without heavy configuration. If a package is missing the script will print instructions.
"""

from pathlib import Path
import sys
import traceback

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

BASE = Path(__file__).resolve().parents[1]  # projects/
DATA_DIR = BASE / 'resources' / 'time-series-prophet'
OUT_DIR = BASE / 'outputs'
OUT_DIR.mkdir(exist_ok=True)


def load_rossmann():
    """Load train.csv from the time-series-prophet repo.

    Returns a DataFrame with parsed Date column.
    """
    f = DATA_DIR / 'train.csv'
    if not f.exists():
        raise FileNotFoundError(f"Expected file not found: {f}\nPlease ensure the repo was cloned and data exists.")
    df = pd.read_csv(f, parse_dates=['Date'])
    return df


def aggregate_daily(df):
    """Aggregate to daily total sales across all stores."""
    daily = df.groupby('Date', as_index=False)['Sales'].sum().rename(columns={'Sales': 'y', 'Date': 'ds'})
    daily = daily.sort_values('ds')
    return daily


def train_prophet_and_forecast(df_daily, periods=30):
    """Train Prophet if available, else raise ImportError for caller to handle.

    Returns: forecast DataFrame and the model object
    """
    try:
        # Prophet recent package name is `prophet` (not fbprophet) in many envs
        from prophet import Prophet
    except Exception:
        try:
            # older installations used fbprophet
            from fbprophet import Prophet
        except Exception:
            raise ImportError('Prophet is not installed. Install with: pip install prophet')

    m = Prophet(yearly_seasonality=True, weekly_seasonality=True, daily_seasonality=False)
    m.fit(df_daily)
    future = m.make_future_dataframe(periods=periods)
    forecast = m.predict(future)
    return forecast, m


def sarimax_baseline_and_forecast(df_daily, periods=30):
    """Simple SARIMAX baseline using statsmodels. This is a fallback if Prophet missing.

    We'll fit an ARIMA(1,1,1) with seasonal (0,1,1,7) as a simple baseline.
    """
    from statsmodels.tsa.statespace.sarimax import SARIMAX

    ts = df_daily.set_index('ds')['y']
    train = ts.iloc[:-periods]
    model = SARIMAX(train, order=(1,1,1), seasonal_order=(0,1,1,7), enforce_stationarity=False, enforce_invertibility=False)
    res = model.fit(disp=False)
    pred = res.get_prediction(start=train.index[0], end=ts.index[-1])
    pred_mean = pred.predicted_mean
    # forecast next periods
    fc = res.get_forecast(steps=periods)
    fc_index = pd.date_range(ts.index[-1] + pd.Timedelta(days=1), periods=periods, freq='D')
    fc_df = pd.DataFrame({'ds': fc_index, 'yhat': fc.predicted_mean.values})
    # create forecast DataFrame compatible shape
    past_df = pd.DataFrame({'ds': ts.index, 'yhat': pred_mean.values})
    forecast = pd.concat([past_df, fc_df], ignore_index=True)
    return forecast, res


def score_holdout(df_daily, forecast_df, holdout_days=30):
    """Compute MAE and RMSE on the last `holdout_days` of the history.

    forecast_df is expected to contain columns ['ds','yhat'] or Prophet's 'yhat'.
    """
    df_hist = df_daily.copy()
    test = df_hist.iloc[-holdout_days:]
    # find predictions for those dates
    pred = forecast_df.set_index('ds').loc[test['ds']]
    y_true = test['y'].values
    y_pred = pred['yhat'].values if 'yhat' in pred.columns else pred['yhat']
    mae = np.mean(np.abs(y_true - y_pred))
    rmse = np.sqrt(np.mean((y_true - y_pred)**2))
    return mae, rmse


def plot_forecast(df_daily, forecast_df, out_png):
    plt.figure(figsize=(10,6))
    plt.plot(df_daily['ds'], df_daily['y'], label='history')
    # forecast_df may have 'yhat' or 'yhat' column, align by ds
    if 'yhat' in forecast_df.columns:
        plt.plot(forecast_df['ds'], forecast_df['yhat'], label='forecast')
    elif 'yhat' in forecast_df.columns:
        plt.plot(forecast_df['ds'], forecast_df['yhat'], label='forecast')
    else:
        # Prophet uses 'yhat' as well - fallback to trying 'yhat'
        if 'yhat' in forecast_df.columns:
            plt.plot(forecast_df['ds'], forecast_df['yhat'], label='forecast')
    plt.xlabel('Date')
    plt.ylabel('Total Sales')
    plt.legend()
    plt.tight_layout()
    plt.savefig(out_png)
    plt.close()


def main():
    print('Loading Rossmann data...')
    try:
        df = load_rossmann()
    except Exception as e:
        print('Failed to load Rossmann train.csv:', e)
        sys.exit(1)

    print('Aggregating daily sales...')
    daily = aggregate_daily(df)
    sample_csv = OUT_DIR / 'sample_daily_sales.csv'
    daily.to_csv(sample_csv, index=False)
    print(f'Wrote aggregated daily sales to: {sample_csv} (rows={len(daily)})')

    # We'll try Prophet first, else SARIMAX fallback
    periods = 30
    try:
        forecast, model = train_prophet_and_forecast(daily, periods=periods)
        # Prophet's forecast has ds and yhat
        forecast_df = forecast[['ds','yhat']]
        print('Prophet forecasting completed.')
    except Exception as e:
        print('Prophet not available or failed:', e)
        print('Falling back to SARIMAX baseline...')
        forecast_df, model = sarimax_baseline_and_forecast(daily, periods=periods)

    # Score on holdout
    try:
        mae, rmse = score_holdout(daily, forecast_df, holdout_days=periods)
        print(f'HOLDOUT (last {periods} days) - MAE: {mae:.2f}, RMSE: {rmse:.2f}')
    except Exception as e:
        print('Could not compute holdout score:', e)

    out_png = OUT_DIR / 'rossmann_forecast.png'
    try:
        plot_forecast(daily, forecast_df, out_png)
        print(f'Forecast plot saved to: {out_png}')
    except Exception as e:
        print('Failed to plot forecast:', e)
        traceback.print_exc()


if __name__ == '__main__':
    main()
