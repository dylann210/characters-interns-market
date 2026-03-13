#!/usr/bin/env python3
"""
Fetch Google Trends data via pytrends library.

Subcommands:
  scan    — Get currently trending searches for a region
  analyze — Deep-dive a single keyword (interest over time, related queries/topics, geo)
  compare — Compare multiple keywords side-by-side

Dependencies: pytrends (pip install pytrends)
Output: JSON to stdout for LLM parsing.
"""

import argparse
import json
import sys
import time

TIMEFRAME_MAP = {
    "1m": "today 1-m",
    "3m": "today 3-m",
    "6m": "today 6-m",
    "12m": "today 12-m",
    "5y": "today 5-y",
}
MAX_RETRIES = 3
RETRY_DELAY_S = 5


def build_pytrends(region: str):
    """Build a TrendReq instance. Imports pytrends lazily for clear error."""
    try:
        from pytrends.request import TrendReq
    except ImportError:
        print("Error: pytrends not installed. Run: pip install pytrends", file=sys.stderr)
        sys.exit(1)
    return TrendReq(hl="en-US", tz=360, geo=region)


def retry_request(fn):
    """Retry a pytrends request with backoff on rate limit (429)."""
    for attempt in range(MAX_RETRIES):
        try:
            return fn()
        except Exception as e:
            err_str = str(e)
            if "429" in err_str and attempt < MAX_RETRIES - 1:
                wait = RETRY_DELAY_S * (attempt + 1)
                print(f"Rate limited, retrying in {wait}s...", file=sys.stderr)
                time.sleep(wait)
                continue
            raise
    return None


def cmd_scan(args):
    """Fetch currently trending searches for a region via realtime trends API."""
    pt = build_pytrends(args.region)
    # Use realtime_trending_searches (replaces deprecated trending_searches)
    df = retry_request(lambda: pt.realtime_trending_searches(pn=args.region.upper()))
    if df is None or df.empty:
        return {"status": "no_data", "region": args.region, "trends": []}
    trends = df["title"].tolist()[:args.limit]
    return {"status": "success", "region": args.region, "count": len(trends), "trends": trends}


def cmd_analyze(args):
    """Deep-dive analysis of a single keyword."""
    timeframe = TIMEFRAME_MAP.get(args.timeframe, "today 3-m")
    pt = build_pytrends(args.region)

    retry_request(lambda: pt.build_payload([args.keyword], timeframe=timeframe, geo=args.region))

    # Interest over time
    iot = retry_request(lambda: pt.interest_over_time())
    interest_data = []
    if iot is not None and not iot.empty and args.keyword in iot.columns:
        for ts, row in iot.iterrows():
            interest_data.append({"date": ts.strftime("%Y-%m-%d"), "value": int(row[args.keyword])})

    # Related queries
    rq = retry_request(lambda: pt.related_queries())
    related_queries = {"top": [], "rising": []}
    if rq and args.keyword in rq:
        kw_rq = rq[args.keyword]
        if kw_rq.get("top") is not None and not kw_rq["top"].empty:
            related_queries["top"] = kw_rq["top"].head(10).to_dict("records")
        if kw_rq.get("rising") is not None and not kw_rq["rising"].empty:
            related_queries["rising"] = kw_rq["rising"].head(10).to_dict("records")

    # Related topics
    rt = retry_request(lambda: pt.related_topics())
    related_topics = {"top": [], "rising": []}
    if rt and args.keyword in rt:
        kw_rt = rt[args.keyword]
        if kw_rt.get("top") is not None and not kw_rt["top"].empty:
            top_topics = kw_rt["top"][["topic_title", "topic_type", "value"]].head(10)
            related_topics["top"] = top_topics.to_dict("records")
        if kw_rt.get("rising") is not None and not kw_rt["rising"].empty:
            cols = [c for c in ["topic_title", "topic_type", "value"] if c in kw_rt["rising"].columns]
            related_topics["rising"] = kw_rt["rising"][cols].head(10).to_dict("records")

    # Interest by region
    ibr = retry_request(lambda: pt.interest_by_region(resolution="COUNTRY"))
    geo_data = []
    if ibr is not None and not ibr.empty and args.keyword in ibr.columns:
        filtered = ibr[ibr[args.keyword] > 0].sort_values(args.keyword, ascending=False).head(15)
        for region_name, row in filtered.iterrows():
            geo_data.append({"region": region_name, "value": int(row[args.keyword])})

    return {
        "status": "success",
        "keyword": args.keyword,
        "region": args.region,
        "timeframe": args.timeframe,
        "interest_over_time": interest_data,
        "related_queries": related_queries,
        "related_topics": related_topics,
        "interest_by_region": geo_data,
    }


def cmd_compare(args):
    """Compare multiple keywords side-by-side."""
    keywords = [k.strip() for k in args.keywords.split(",") if k.strip()]
    if len(keywords) < 2:
        print("Error: provide at least 2 comma-separated keywords", file=sys.stderr)
        sys.exit(1)
    if len(keywords) > 5:
        keywords = keywords[:5]
        print("Warning: trimmed to 5 keywords (pytrends limit)", file=sys.stderr)

    timeframe = TIMEFRAME_MAP.get(args.timeframe, "today 12-m")
    pt = build_pytrends(args.region)

    retry_request(lambda: pt.build_payload(keywords, timeframe=timeframe, geo=args.region))

    iot = retry_request(lambda: pt.interest_over_time())
    series = {}
    if iot is not None and not iot.empty:
        for kw in keywords:
            if kw in iot.columns:
                series[kw] = [
                    {"date": ts.strftime("%Y-%m-%d"), "value": int(row[kw])}
                    for ts, row in iot.iterrows()
                ]

    return {
        "status": "success",
        "keywords": keywords,
        "region": args.region,
        "timeframe": args.timeframe,
        "interest_over_time": series,
    }


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        description="Fetch Google Trends data (pytrends wrapper).",
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    sub = p.add_subparsers(dest="command", required=True)

    # scan
    sc = sub.add_parser("scan", help="Get trending searches for a region")
    sc.add_argument("--region", default="US", help="Region code: US, GB, JP, SG, etc.")
    sc.add_argument("--limit", type=int, default=20, help="Max results (default: 20)")

    # analyze
    an = sub.add_parser("analyze", help="Deep-dive a single keyword")
    an.add_argument("--keyword", required=True, help="Keyword to analyze")
    an.add_argument("--region", default="US", help="Region code")
    an.add_argument("--timeframe", default="3m", choices=TIMEFRAME_MAP.keys(), help="Timeframe")

    # compare
    co = sub.add_parser("compare", help="Compare multiple keywords")
    co.add_argument("--keywords", required=True, help="Comma-separated keywords (max 5)")
    co.add_argument("--region", default="US", help="Region code")
    co.add_argument("--timeframe", default="12m", choices=TIMEFRAME_MAP.keys(), help="Timeframe")

    return p


def main():
    parser = build_parser()
    args = parser.parse_args()

    commands = {"scan": cmd_scan, "analyze": cmd_analyze, "compare": cmd_compare}
    try:
        result = commands[args.command](args)
    except Exception as e:
        print(json.dumps({"status": "error", "message": str(e)}), file=sys.stderr)
        sys.exit(1)

    print(json.dumps(result, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
