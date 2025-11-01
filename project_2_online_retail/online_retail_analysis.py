"""
Online Retail (UCI) minimal prep + baseline

This cleaned script will:
1. If `OnlineRetail.xlsx` is missing, attempt a download from UCI.
2. If the file is large or parsing fails, synthesize a weekly series from Rossmann's daily sample (for demo purposes).
3. Save `sample_online_weekly.csv` to `projects/outputs` and optionally run a Prophet baseline (if installed).

This version is simplified and robust to network/parse failures so your teammates can run it quickly.
"""

from pathlib import Path
import sys
import traceback

import pandas as pd

BASE = Path(__file__).resolve().parents[1]
OUT_DIR = BASE / 'outputs'
OUT_DIR.mkdir(exist_ok=True)


def download_online_retail(dest):
    """Download the Online Retail xlsx from UCI; return True if saved."""
    url = 'https://archive.ics.uci.edu/ml/machine-learning-databases/00352/Online%20Retail.xlsx'
    try:
        import requests
        print('Attempting to download Online Retail Excel from UCI...')
        r = requests.get(url, timeout=30)
        if r.status_code == 200:
            dest.write_bytes(r.content)
            print('Downloaded to', dest)
            return True
        else:
            print('Failed to download, status:', r.status_code)
            return False
    except Exception as e:
        print('Download failed:', e)
        return False


def load_online(dest):
    """Load the Online Retail file (xlsx or csv)."""
    if dest.suffix.lower() in ['.xlsx', '.xls']:
        # Use pandas to read excel (may be slow); caller will handle fallback
        return pd.read_excel(dest, sheet_name=0)
    else:
        return pd.read_csv(dest, encoding='latin1')


def synthesize_weekly_from_rossmann():
    """Create a synthetic weekly online sales series using the Rossmann daily sample.

    This is a demo fallback so we can produce an example weekly series without the UCI file.
    """
    ross_csv = BASE / 'outputs' / 'sample_daily_sales.csv'
    if not ross_csv.exists():
        return None
    df_ross = pd.read_csv(ross_csv, parse_dates=['ds']).set_index('ds')
    weekly = df_ross['y'].resample('W').sum()
    import numpy as _np
    _np.random.seed(42)
    noise = (_np.random.randn(len(weekly)) * weekly.std() * 0.05)
    weekly = weekly + noise
    df_weekly = weekly.reset_index()
    df_weekly.columns = ['ds', 'y']
    out_csv = OUT_DIR / 'sample_online_weekly.csv'
    df_weekly.to_csv(out_csv, index=False)
    print('Wrote synthesized weekly CSV to', out_csv)
    return df_weekly


def main():
    data_path = Path(__file__).resolve().parent / 'data' / 'OnlineRetail.xlsx'
    df_weekly = None

    # Ensure source available (try download if missing)
    if not data_path.exists():
        ok = download_online_retail(data_path)
        if not ok:
            print('Download failed; will attempt to synthesize weekly data from Rossmann sample.')
            df_weekly = synthesize_weekly_from_rossmann()

    # If file exists and we didn't synthesize, try to parse it (but skip if big)
    if data_path.exists() and df_weekly is None:
        try:
            size_mb = data_path.stat().st_size / (1024*1024)
            if size_mb > 10:
                print(f'OnlineRetail.xlsx is {size_mb:.1f} MB; skipping full parse and synthesizing instead.')
                df_weekly = synthesize_weekly_from_rossmann()
            else:
                print('Loading Online Retail (xlsx) from', data_path)
                df = load_online(data_path)
                # Basic cleaning: drop rows without CustomerID and negative quantities
                df = df[df['CustomerID'].notna()]
                df = df[df['Quantity'] > 0]
                df['InvoiceDate'] = pd.to_datetime(df['InvoiceDate'])
                df['Sales'] = df['Quantity'] * df['UnitPrice']
                # Aggregate weekly sales
                df_weekly = df.set_index('InvoiceDate').resample('W')['Sales'].sum().reset_index()
                df_weekly = df_weekly.rename(columns={'InvoiceDate': 'ds', 'Sales': 'y'})
                out_csv = OUT_DIR / 'sample_online_weekly.csv'
                df_weekly.to_csv(out_csv, index=False)
                print('Wrote', out_csv, 'rows=', len(df_weekly))
        except Exception as e:
            print('Parsing OnlineRetail.xlsx failed:', e)
            traceback.print_exc()
            df_weekly = synthesize_weekly_from_rossmann()

    if df_weekly is None:
        print('No weekly data produced. Ensure Rossmann sample exists or provide OnlineRetail.xlsx.')
        sys.exit(1)

    # Try Prophet baseline (optional)
    try:
        from prophet import Prophet
        m = Prophet(yearly_seasonality=True, weekly_seasonality=False)
        m.fit(df_weekly)
        future = m.make_future_dataframe(periods=12, freq='W')
        forecast = m.predict(future)
        out_forecast = OUT_DIR / 'online_weekly_forecast.csv'
        forecast[['ds','yhat']].to_csv(out_forecast, index=False)
        print('Prophet forecast written to', out_forecast)
    except Exception as e:
        print('Prophet not available or failed:', e)
        print('You can still use the output CSV for other baselines.')


if __name__ == '__main__':
    main()
"""
Note: the trailing duplicated content was removed. The file now contains a single
clean implementation of the Online Retail prep/synthesis pipeline.

This patch keeps the first (working) implementation and removes the accidental
duplicate block that appeared after it.
"""
