#!/usr/bin/env python3
"""Fetch YouTube video data (transcript + stats) for viral content analysis.

Subcommands:
  decode --url "youtube_url"      Fetch transcript + stats → JSON stdout
  decode --text "raw transcript"  Wrap raw text as JSON → stdout
  batch  --urls "url1,url2,url3"  Fetch multiple videos → JSON array stdout

Dependencies: youtube_transcript_api, google-api-python-client (optional)
Env: YOUTUBE_API_KEY (optional — falls back to transcript-only mode)
"""
from __future__ import annotations
import argparse, json, os, re, sys
from datetime import datetime

_YT_URL_RE = re.compile(
    r"(?:youtube\.com/watch\?v=|youtu\.be/|youtube\.com/shorts/)([\w-]{11})"
)


def extract_video_id(url: str) -> str:
    m = _YT_URL_RE.search(url)
    if not m:
        raise ValueError(f"Invalid YouTube URL: {url}")
    return m.group(1)


def fetch_transcript(video_id: str) -> str | None:
    """Return full transcript text, or None if unavailable."""
    try:
        from youtube_transcript_api import YouTubeTranscriptApi
        api = YouTubeTranscriptApi()
        fetched = api.fetch(video_id)
        return " ".join(s.text for s in fetched)
    except ImportError:
        print("Warning: youtube_transcript_api not installed.", file=sys.stderr)
        return None
    except Exception as exc:
        print(f"Warning: transcript unavailable — {exc}", file=sys.stderr)
        return None


def fetch_video_stats(video_id: str, api_key: str) -> dict:
    """Fetch title, views, likes, comments, duration, channel via YouTube Data API v3."""
    try:
        from googleapiclient.discovery import build
        yt = build("youtube", "v3", developerKey=api_key)
        resp = yt.videos().list(part="snippet,statistics,contentDetails", id=video_id).execute()
        items = resp.get("items", [])
        if not items:
            raise ValueError(f"Video not found: {video_id}")
        snippet, stats, details = items[0]["snippet"], items[0].get("statistics", {}), items[0].get("contentDetails", {})
        return {
            "title": snippet.get("title", ""), "channel": snippet.get("channelTitle", ""),
            "publish_date": snippet.get("publishedAt", ""),
            "views": int(stats.get("viewCount", 0)), "likes": int(stats.get("likeCount", 0)),
            "comments": int(stats.get("commentCount", 0)), "duration": details.get("duration", ""),
        }
    except ImportError:
        print("Warning: google-api-python-client not installed.", file=sys.stderr)
        return {}
    except Exception as exc:
        print(f"Warning: API stats unavailable — {exc}", file=sys.stderr)
        return {}


def _make_entry(video_id="", url="", stats=None, transcript="") -> dict:
    """Build standardized output dict."""
    s = stats or {}
    return {
        "video_id": video_id, "url": url,
        "title": s.get("title", ""), "channel": s.get("channel", ""),
        "publish_date": s.get("publish_date", ""), "views": s.get("views", 0),
        "likes": s.get("likes", 0), "comments": s.get("comments", 0),
        "duration": s.get("duration", ""), "transcript": transcript,
        "fetched_at": datetime.now(tz=__import__('datetime').timezone.utc).isoformat(),
    }


def decode_video(url: str) -> dict:
    video_id = extract_video_id(url)
    api_key = os.environ.get("YOUTUBE_API_KEY", "")
    stats = fetch_video_stats(video_id, api_key) if api_key else {}
    transcript = fetch_transcript(video_id) or ""
    return _make_entry(video_id, url.strip(), stats, transcript)


def wrap_raw_text(text: str) -> dict:
    return _make_entry(transcript=text.strip())


def main() -> int:
    try:
        parser = argparse.ArgumentParser(description="Fetch YouTube video data for viral content analysis.")
        sub = parser.add_subparsers(dest="command", required=True)
        dec = sub.add_parser("decode", help="Decode a single video or raw text")
        dec_input = dec.add_mutually_exclusive_group(required=True)
        dec_input.add_argument("--url", help="YouTube video URL")
        dec_input.add_argument("--text", help="Raw transcript text")
        bat = sub.add_parser("batch", help="Decode multiple videos")
        bat.add_argument("--urls", required=True, help="Comma-separated YouTube URLs")
        args = parser.parse_args()

        if args.command == "decode":
            result = decode_video(args.url) if args.url else wrap_raw_text(args.text)
            print(json.dumps(result, ensure_ascii=False, indent=2))
        elif args.command == "batch":
            urls = [u.strip() for u in args.urls.split(",") if u.strip()]
            if not urls:
                print("Error: --urls must contain at least one URL.", file=sys.stderr)
                return 2
            results = []
            for url in urls:
                try:
                    results.append(decode_video(url))
                except ValueError as exc:
                    print(f"Warning: skipping {url} — {exc}", file=sys.stderr)
            print(json.dumps(results, ensure_ascii=False, indent=2))
        return 0
    except ValueError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2
    except KeyboardInterrupt:
        return 130
    except Exception:
        import traceback; traceback.print_exc(); return 1


if __name__ == "__main__":
    raise SystemExit(main())
