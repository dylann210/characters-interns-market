"""FRED data fetcher module — pulls 8 macro series, computes derived metrics."""

import os
import sys
from datetime import datetime, timedelta

import pandas as pd
from fredapi import Fred

SERIES_CONFIG = {
    "FEDFUNDS": {"name": "Federal Funds Rate", "unit": "%"},
    "CPIAUCSL": {"name": "CPI All Urban", "unit": "index"},
    "CPILFESL": {"name": "Core CPI", "unit": "index"},
    "GDP": {"name": "GDP", "unit": "bil_usd"},
    "UNRATE": {"name": "Unemployment Rate", "unit": "%"},
    "DGS10": {"name": "10Y Treasury", "unit": "%"},
    "DGS2": {"name": "2Y Treasury", "unit": "%"},
    "DTWEXBGS": {"name": "USD Index", "unit": "index"},
}


def validate_api_key():
    """Check FRED_API_KEY env var. Exit with instructions if missing."""
    key = os.getenv("FRED_API_KEY")
    if not key:
        sys.exit(
            "ERROR: FRED_API_KEY not set.\n"
            "Register free at https://fred.stlouisfed.org/docs/api/api_key.html\n"
            "Then: export FRED_API_KEY=your_key_here"
        )
    return key


def fetch_all_series(months=24):
    """Pull 8 FRED series, return dict of {series_id: pd.DataFrame[date, value]}."""
    api_key = validate_api_key()
    fred = Fred(api_key=api_key)
    start_date = (datetime.now() - timedelta(days=months * 30)).strftime("%Y-%m-%d")

    data = {}
    fetch_errors = 0
    for series_id in SERIES_CONFIG:
        try:
            series = fred.get_series(series_id, observation_start=start_date)
            series = series.dropna()
            if series.empty:
                print(f"WARNING: {series_id} returned empty data, skipping")
                continue
            df = pd.DataFrame({"date": series.index, "value": series.values})
            df["date"] = pd.to_datetime(df["date"])
            data[series_id] = df
        except Exception as e:
            fetch_errors += 1
            if fetch_errors == 1:
                print(f"Failed to fetch {series_id}: {e}")
            if fetch_errors >= 3:
                sys.exit(
                    f"ERROR: {fetch_errors} series failed. "
                    "Check your FRED_API_KEY is valid and you have internet access."
                )
    return data


def _latest(data, series_id):
    """Get latest value for a series, or None."""
    if series_id not in data or data[series_id].empty:
        return None
    return float(data[series_id]["value"].iloc[-1])


def _prev_value(data, series_id, offset=1):
    """Get value at offset from end, or None."""
    if series_id not in data or len(data[series_id]) < offset + 1:
        return None
    return float(data[series_id]["value"].iloc[-(offset + 1)])


def _yoy_pct(data, series_id):
    """Compute year-over-year % change for index series."""
    if series_id not in data or len(data[series_id]) < 2:
        return None, None
    df = data[series_id].copy()
    latest = df["value"].iloc[-1]
    # Find value ~12 months ago
    target_date = df["date"].iloc[-1] - pd.DateOffset(months=12)
    past = df[df["date"] <= target_date]
    if past.empty:
        return None, None
    base = past["value"].iloc[-1]
    if base == 0:
        return None, None
    return round((latest - base) / base * 100, 2), round(base, 2)


def compute_derived_metrics(data):
    """Compute yield curve spread, CPI YoY, fed rate change."""
    dgs10 = _latest(data, "DGS10")
    dgs2 = _latest(data, "DGS2")

    spread = round(dgs10 - dgs2, 2) if dgs10 is not None and dgs2 is not None else None
    if spread is not None:
        if spread < 0:
            curve_status = "inverted"
        elif spread <= 0.25:
            curve_status = "flat"
        else:
            curve_status = "normal"
    else:
        curve_status = "positive"

    cpi_yoy, _ = _yoy_pct(data, "CPIAUCSL")
    core_cpi_yoy, _ = _yoy_pct(data, "CPILFESL")

    fed_current = _latest(data, "FEDFUNDS")
    fed_prev = _prev_value(data, "FEDFUNDS")
    fed_change = round(fed_current - fed_prev, 2) if fed_current is not None and fed_prev is not None else None

    return {
        "yield_curve_spread": spread,
        "yield_curve_status": curve_status,
        "cpi_yoy_pct": cpi_yoy,
        "core_cpi_yoy_pct": core_cpi_yoy,
        "fed_rate_change": fed_change,
    }


def build_summary_json(data, metrics, months=24, dashboard_path="output/macro_dashboard.html"):
    """Build structured summary dict with indicators and signals."""
    fed = _latest(data, "FEDFUNDS")
    fed_prev = _prev_value(data, "FEDFUNDS")
    unemp = _latest(data, "UNRATE")
    unemp_prev = _prev_value(data, "UNRATE")
    dgs10 = _latest(data, "DGS10")
    dgs2 = _latest(data, "DGS2")
    usd = _latest(data, "DTWEXBGS")
    usd_prev = _prev_value(data, "DTWEXBGS")
    gdp = _latest(data, "GDP")

    # Compute previous month CPI YoY for change tracking
    cpi_yoy = metrics.get("cpi_yoy_pct")
    core_cpi_yoy = metrics.get("core_cpi_yoy_pct")
    spread = metrics.get("yield_curve_spread")
    fed_change = metrics.get("fed_rate_change")

    # Signal logic
    if fed_change is not None:
        if fed_change > 0:
            fed_stance = "hawkish_hike"
        elif fed_change < 0:
            fed_stance = "dovish_cut"
        else:
            fed_stance = "hold"
    else:
        fed_stance = "unknown"

    inflation_trend = "stable"
    if cpi_yoy is not None and cpi_yoy > 3.0:
        inflation_trend = "rising"
    elif cpi_yoy is not None and cpi_yoy < 2.0:
        inflation_trend = "falling"

    curve_status = metrics.get("yield_curve_status", "unknown")
    if curve_status == "inverted":
        recession_risk = "high"
    elif curve_status == "flat":
        recession_risk = "moderate"
    else:
        recession_risk = "low"

    # GDP-based growth outlook
    growth_outlook = "moderate"
    if gdp is not None and gdp > 25000:
        growth_outlook = "strong"

    return {
        "generated_at": datetime.now().isoformat(),
        "data_range_months": months,
        "indicators": {
            "fed_funds_rate": {"current": fed, "prev_month": fed_prev, "change": fed_change},
            "cpi_yoy": {"current": cpi_yoy},
            "core_cpi_yoy": {"current": core_cpi_yoy},
            "gdp": {"current": gdp},
            "unemployment": {"current": unemp, "prev_month": unemp_prev,
                             "change": round(unemp - unemp_prev, 2) if unemp and unemp_prev else None},
            "treasury_10y": {"current": dgs10},
            "treasury_2y": {"current": dgs2},
            "yield_curve_spread": {"current": spread, "status": curve_status},
            "usd_index": {"current": usd, "prev_month": usd_prev,
                          "change": round(usd - usd_prev, 2) if usd and usd_prev else None},
        },
        "signals": {
            "fed_stance": fed_stance,
            "inflation_trend": inflation_trend,
            "growth_outlook": growth_outlook,
            "recession_risk": recession_risk,
            "yield_curve_signal": curve_status,
        },
        "dashboard_path": dashboard_path,
    }
