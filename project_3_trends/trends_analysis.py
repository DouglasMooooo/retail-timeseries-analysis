#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Google Trends + Sales Integration Script

This unified script demonstrates three execution modes:
1. --mode simple:  Basic integration without external libraries (minimal dependencies)
2. --mode offline: Full SARIMAX modeling with synthetic trends (no internet required)
3. --mode online:  Fetch real Google Trends data (requires pytrends + internet)

Usage:
    python trends_analysis.py --mode simple
    python trends_analysis.py --mode offline
    python trends_analysis.py --mode online

Default: offline mode (balanced complexity and robustness)

Author: Data Analysis Team
Date: 2025-11-02
"""

import argparse
import sys
from pathlib import Path
from typing import Optional, Tuple

import pandas as pd
import numpy as np


# ============================================================================
# SETUP & PATHS
# ============================================================================

BASE = Path(__file__).resolve().parent.parent  # projects/
OUT_DIR = BASE / 'outputs'
OUT_DIR.mkdir(exist_ok=True)


def load_rossmann_sales() -> pd.DataFrame:
    """Load aggregated daily Rossmann sales from outputs.
    
    Returns:
        DataFrame with columns ['ds', 'y']
        
    Raises:
        FileNotFoundError: if sample_daily_sales.csv not found
    """
    rossmann_csv = OUT_DIR / 'sample_daily_sales.csv'
    if not rossmann_csv.exists():
        raise FileNotFoundError(
            f'Rossmann sales CSV not found: {rossmann_csv}\n'
            'Please run rossmann_analysis.py first.'
        )
    
    sales = pd.read_csv(rossmann_csv, parse_dates=['ds'])
    print(f'✓ Loaded {len(sales)} daily sales records')
    print(f'  Date range: {sales["ds"].min().date()} to {sales["ds"].max().date()}')
    return sales


# ============================================================================
# MODE 1: SIMPLE (minimal dependencies)
# ============================================================================

def synthesize_trend_simple(sales_index: pd.DatetimeIndex, keyword: str = 'air fryer') -> pd.DataFrame:
    """Synthesize simple trend data for demonstration.
    
    Args:
        sales_index: DatetimeIndex from sales data
        keyword: keyword name (for documentation)
        
    Returns:
        DataFrame with columns ['ds', 'trend']
    """
    np.random.seed(42)
    n = len(sales_index)
    t = np.arange(n)
    
    # Simple composite signal: trend + seasonality + noise
    trend_vals = (
        35 +
        20 * np.sin(2 * np.pi * t / 365) +
        15 * np.cos(2 * np.pi * t / 100) +
        5 * np.sin(2 * np.pi * t / 30) +
        np.random.randn(n) * 4
    )
    trend_vals = np.clip(trend_vals, 0, 100)
    
    return pd.DataFrame({'ds': sales_index, 'trend': trend_vals})


def run_simple_mode(keyword: str = 'air fryer') -> None:
    """Run simple mode: load sales, synthesize trends, compute correlation, save output.
    
    Args:
        keyword: search keyword for output naming
    """
    print('\n' + '=' * 70)
    print('MODE: SIMPLE (minimal dependencies)')
    print('=' * 70)
    
    # Load sales
    sales = load_rossmann_sales()
    
    # Synthesize trends
    print(f'\nGenerating synthetic trends for "{keyword}"...')
    trend = synthesize_trend_simple(sales['ds'], keyword=keyword)
    print(f'✓ Synthesized {len(trend)} trend data points')
    print(f'  Trend range: [{trend["trend"].min():.1f}, {trend["trend"].max():.1f}]')
    
    # Align & merge
    print('\nAligning sales and trends...')
    combined = pd.merge(sales, trend, on='ds', how='inner')
    print(f'✓ Combined: {len(combined)} aligned data points')
    
    # Correlation
    print('\nComputing correlation...')
    corr = combined['y'].corr(combined['trend'])
    print(f'  Pearson correlation: {corr:.4f}')
    
    # Linear regression (numpy polyfit)
    print('\nFitting simple linear model...')
    z = np.polyfit(combined['trend'].values, combined['y'].values, 1)
    y_pred = z[0] * combined['trend'].values + z[1]
    mae = np.mean(np.abs(combined['y'].values - y_pred))
    rmse = np.sqrt(np.mean((combined['y'].values - y_pred) ** 2))
    
    print(f'  Model: Sales ≈ {z[0]:.4f} * Trend + {z[1]:.2f}')
    print(f'  Fit quality (all data):')
    print(f'    MAE:  {mae:.2f}')
    print(f'    RMSE: {rmse:.2f}')
    
    # Save output
    out_csv = OUT_DIR / f'combined_sales_trend_{keyword.replace(" ","_")}.csv'
    combined.to_csv(out_csv, index=False)
    print(f'\n✓ Saved combined data to: {out_csv}')
    
    print('\n' + '=' * 70)
    print('✓ SIMPLE mode completed successfully!')
    print('=' * 70)


# ============================================================================
# MODE 2: OFFLINE (full modeling, synthetic trends, no internet)
# ============================================================================

def synthesize_trend_offline(sales_index: pd.DatetimeIndex, keyword: str = 'air fryer') -> pd.DataFrame:
    """Synthesize richer trend data with multiple periodic components.
    
    Args:
        sales_index: DatetimeIndex from sales data
        keyword: keyword name (for documentation)
        
    Returns:
        DataFrame with columns ['ds', 'trend']
    """
    np.random.seed(42)
    n = len(sales_index)
    t = np.arange(n)
    
    # Multi-component synthetic trend (more realistic for offline demo)
    trend_vals = (
        35 +                                    # baseline
        20 * np.sin(2 * np.pi * t / 365) +     # yearly
        15 * np.cos(2 * np.pi * t / 100) +     # quasi-quarterly
        5 * np.sin(2 * np.pi * t / 30) +       # monthly
        np.random.randn(n) * 4                 # noise
    )
    trend_vals = np.clip(trend_vals, 0, 100)
    
    return pd.DataFrame({'ds': sales_index, 'trend': trend_vals})


def run_offline_mode(keyword: str = 'air fryer') -> None:
    """Run offline mode: load sales, synthesize trends, fit SARIMAX with exog, save output.
    
    Args:
        keyword: search keyword for output naming
    """
    print('\n' + '=' * 70)
    print('MODE: OFFLINE (full modeling, no internet required)')
    print('=' * 70)
    
    # Load sales
    sales = load_rossmann_sales()
    
    # Synthesize trends
    print(f'\nGenerating offline synthetic trends for "{keyword}"...')
    trend = synthesize_trend_offline(sales['ds'], keyword=keyword)
    print(f'✓ Synthesized {len(trend)} trend data points')
    print(f'  Trend range: [{trend["trend"].min():.1f}, {trend["trend"].max():.1f}]')
    
    # Align & merge
    print('\nAligning sales and trends...')
    combined = pd.merge(sales, trend, on='ds', how='inner')
    print(f'✓ Combined: {len(combined)} aligned data points')
    
    # Try SARIMAX with exog
    print('\nFitting SARIMAX with trend as exogenous variable...')
    try:
        from statsmodels.tsa.statespace.sarimax import SARIMAX
    except ImportError:
        print('  ⚠ statsmodels not installed. Skipping SARIMAX.')
        print('    Install with: pip install statsmodels')
        # Fall back to simple regression
        print('\nFalling back to simple linear regression...')
        z = np.polyfit(combined['trend'].values, combined['y'].values, 1)
        y_pred = z[0] * combined['trend'].values + z[1]
        mae = np.mean(np.abs(combined['y'].values - y_pred))
        rmse = np.sqrt(np.mean((combined['y'].values - y_pred) ** 2))
        print(f'  Model: Sales ≈ {z[0]:.4f} * Trend + {z[1]:.2f}')
        print(f'  MAE: {mae:.2f}, RMSE: {rmse:.2f}')
    else:
        # Use SARIMAX
        series = combined.set_index('ds')
        endog = series['y']
        exog = series[['trend']]
        
        # Train/test split: last 30 days as test
        split = int(len(series) - 30)
        train_endog = endog.iloc[:split]
        test_endog = endog.iloc[split:]
        train_exog = exog.iloc[:split]
        test_exog = exog.iloc[split:]
        
        try:
            model = SARIMAX(
                train_endog,
                exog=train_exog,
                order=(1, 1, 1),
                seasonal_order=(0, 1, 1, 7),
                enforce_stationarity=False,
                enforce_invertibility=False
            )
            res = model.fit(disp=False, maxiter=100)
            pred = res.get_forecast(steps=len(test_endog), exog=test_exog)
            pred_mean = pred.predicted_mean
            
            mae = np.mean(np.abs(test_endog.values - pred_mean.values))
            rmse = np.sqrt(np.mean((test_endog.values - pred_mean.values) ** 2))
            
            print(f'  ✓ SARIMAX fitted successfully')
            print(f'  Test set performance (last 30 days):')
            print(f'    MAE:  {mae:.2f}')
            print(f'    RMSE: {rmse:.2f}')
        except Exception as e:
            print(f'  ⚠ SARIMAX fitting failed: {e}')
            print('    Falling back to simple regression...')
            z = np.polyfit(combined['trend'].values, combined['y'].values, 1)
            y_pred = z[0] * combined['trend'].values + z[1]
            mae = np.mean(np.abs(combined['y'].values - y_pred))
            rmse = np.sqrt(np.mean((combined['y'].values - y_pred) ** 2))
            print(f'  Model: Sales ≈ {z[0]:.4f} * Trend + {z[1]:.2f}')
            print(f'  MAE: {mae:.2f}, RMSE: {rmse:.2f}')
    
    # Save output
    out_csv = OUT_DIR / f'combined_sales_trend_{keyword.replace(" ","_")}.csv'
    combined.to_csv(out_csv, index=False)
    print(f'\n✓ Saved combined data to: {out_csv}')
    
    print('\n' + '=' * 70)
    print('✓ OFFLINE mode completed successfully!')
    print('=' * 70)


# ============================================================================
# MODE 3: ONLINE (fetch real Google Trends, full modeling)
# ============================================================================

def fetch_trend_online(keyword: str, timeframe: str = '2013-01-01 2015-12-31', geo: str = 'US') -> Optional[pd.DataFrame]:
    """Fetch real Google Trends data using pytrends.
    
    Args:
        keyword: search keyword
        timeframe: date range in format 'YYYY-MM-DD YYYY-MM-DD'
        geo: geographic region code (default US)
        
    Returns:
        DataFrame with columns ['ds', 'trend'], or None if fetch fails
    """
    try:
        from pytrends.request import TrendReq
    except ImportError:
        print('  ⚠ pytrends not installed. Install with: pip install pytrends')
        return None
    
    try:
        print(f'  Fetching Google Trends for "{keyword}" (timeframe: {timeframe})...')
        pytrends = TrendReq(hl='en-US', tz=360)
        pytrends.build_payload([keyword], timeframe=timeframe, geo=geo)
        df = pytrends.interest_over_time()
        
        if df.empty:
            print(f'  ⚠ Google Trends returned empty result for "{keyword}"')
            return None
        
        df = df.reset_index().rename(columns={'date': 'ds', keyword: 'trend'})
        df = df[['ds', 'trend']]
        print(f'  ✓ Fetched {len(df)} data points from Google Trends')
        return df
        
    except Exception as e:
        print(f'  ⚠ Failed to fetch Google Trends: {e}')
        return None


def run_online_mode(keyword: str = 'air fryer') -> None:
    """Run online mode: fetch real Google Trends, fit SARIMAX with exog, save output.
    
    Args:
        keyword: search keyword for Google Trends
    """
    print('\n' + '=' * 70)
    print('MODE: ONLINE (fetch real Google Trends + full modeling)')
    print('=' * 70)
    
    # Load sales
    sales = load_rossmann_sales()
    
    # Fetch real trends
    print(f'\nFetching real Google Trends for "{keyword}"...')
    timeframe = f'{sales["ds"].min().date()} {sales["ds"].max().date()}'
    trend = fetch_trend_online(keyword, timeframe=timeframe)
    
    if trend is None:
        print('\n⚠ Could not fetch real Google Trends.')
        print('Falling back to offline mode (synthetic trends)...\n')
        run_offline_mode(keyword)
        return
    
    print(f'✓ Successfully fetched Google Trends data')
    print(f'  Trend range: [{trend["trend"].min():.1f}, {trend["trend"].max():.1f}]')
    
    # Align & merge (may need to resample if frequency mismatch)
    print('\nAligning sales and trends...')
    combined = pd.merge(sales, trend, on='ds', how='inner')
    
    if combined.empty:
        print('  ⚠ No date overlap after inner join. Attempting weekly resampling...')
        sales['ds'] = pd.to_datetime(sales['ds'])
        trend['ds'] = pd.to_datetime(trend['ds'])
        sales_w = sales.set_index('ds')['y'].resample('W').sum()
        trend_w = trend.set_index('ds')['trend'].resample('W').mean()
        combined = pd.DataFrame({
            'ds': sales_w.index,
            'y': sales_w.values,
            'trend': trend_w.values
        })
        print(f'  ✓ Resampled to weekly: {len(combined)} data points')
    else:
        print(f'✓ Combined: {len(combined)} aligned data points')
    
    # Try SARIMAX
    print('\nFitting SARIMAX with trend as exogenous variable...')
    try:
        from statsmodels.tsa.statespace.sarimax import SARIMAX
    except ImportError:
        print('  ⚠ statsmodels not installed. Skipping SARIMAX.')
        print('    Install with: pip install statsmodels')
    else:
        series = combined.set_index('ds')
        endog = series['y']
        exog = series[['trend']]
        
        # Train/test split: last 30 days as test (or last 4 weeks if weekly)
        split = max(int(len(series) - 30), int(len(series) * 0.8))
        train_endog = endog.iloc[:split]
        test_endog = endog.iloc[split:]
        train_exog = exog.iloc[:split]
        test_exog = exog.iloc[split:]
        
        try:
            # Adjust seasonality based on data frequency
            seasonal_order = (0, 1, 1, 7) if len(series) > 365 else (0, 1, 1, 4)
            
            model = SARIMAX(
                train_endog,
                exog=train_exog,
                order=(1, 1, 1),
                seasonal_order=seasonal_order,
                enforce_stationarity=False,
                enforce_invertibility=False
            )
            res = model.fit(disp=False, maxiter=100)
            pred = res.get_forecast(steps=len(test_endog), exog=test_exog)
            pred_mean = pred.predicted_mean
            
            mae = np.mean(np.abs(test_endog.values - pred_mean.values))
            rmse = np.sqrt(np.mean((test_endog.values - pred_mean.values) ** 2))
            
            print(f'  ✓ SARIMAX fitted successfully')
            print(f'  Test set performance:')
            print(f'    MAE:  {mae:.2f}')
            print(f'    RMSE: {rmse:.2f}')
        except Exception as e:
            print(f'  ⚠ SARIMAX fitting failed: {e}')
    
    # Save output
    out_csv = OUT_DIR / f'combined_sales_trend_{keyword.replace(" ","_")}.csv'
    combined.to_csv(out_csv, index=False)
    print(f'\n✓ Saved combined data to: {out_csv}')
    
    print('\n' + '=' * 70)
    print('✓ ONLINE mode completed successfully!')
    print('=' * 70)


# ============================================================================
# MAIN & CLI
# ============================================================================

def main():
    parser = argparse.ArgumentParser(
        description='Google Trends + Sales Integration (multiple modes)',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog='''
Examples:
  python trends_analysis.py --mode simple      (minimal deps, fast)
  python trends_analysis.py --mode offline     (full model, no internet)
  python trends_analysis.py --mode online      (real Trends, requires pytrends)
  python trends_analysis.py                    (default: offline)
        '''
    )
    parser.add_argument(
        '--mode',
        choices=['simple', 'offline', 'online'],
        default='offline',
        help='Execution mode (default: offline)'
    )
    parser.add_argument(
        '--keyword',
        default='air fryer',
        help='Search keyword for Google Trends (default: air fryer)'
    )
    
    args = parser.parse_args()
    
    try:
        if args.mode == 'simple':
            run_simple_mode(keyword=args.keyword)
        elif args.mode == 'offline':
            run_offline_mode(keyword=args.keyword)
        elif args.mode == 'online':
            run_online_mode(keyword=args.keyword)
    except Exception as e:
        print(f'\n✗ Error: {e}', file=sys.stderr)
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == '__main__':
    main()
