"""Unit tests for search_models.py — uses a 5-model mock fixture, no external deps."""

import json
import os
import tempfile

import pytest

from search_models import load_models, search, tokenize, list_categories, format_results

# ---------------------------------------------------------------------------
# Fixtures
# ---------------------------------------------------------------------------

MOCK_MODELS = [
    {
        "name": "Anchor Pricing",
        "category": "pricing",
        "description": "First price seen anchors perception of subsequent prices.",
        "application": "Show expensive tier first to make target tier feel reasonable.",
        "tags": ["pricing", "anchor", "perception", "conversion"],
        "challenge_keywords": ["price", "tier"],
    },
    {
        "name": "Social Proof",
        "category": "persuasion",
        "description": "People trust what others endorse. Testimonials build credibility.",
        "application": "Display reviews, logos, and testimonial quotes prominently.",
        "tags": ["trust", "testimonials", "reviews", "credibility"],
        "challenge_keywords": ["trust", "doubt"],
    },
    {
        "name": "Scarcity Effect",
        "category": "persuasion",
        "description": "Limited availability raises urgency and perceived value.",
        "application": "Use low-stock warnings and countdown timers to drive action.",
        "tags": ["urgency", "scarcity", "limited", "FOMO"],
        "challenge_keywords": ["urgency", "hesitation"],
    },
    {
        "name": "Activation Energy",
        "category": "design",
        "description": "High starting friction prevents action even for easy tasks.",
        "application": "Reduce onboarding friction: pre-fill forms, offer quick-win templates.",
        "tags": ["onboarding", "friction", "conversion", "first-step"],
        "challenge_keywords": ["drop-off", "churn"],
    },
    {
        "name": "Loss Aversion",
        "category": "foundational",
        "description": "Losses feel twice as painful as equivalent gains.",
        "application": "Frame offers as avoiding loss rather than achieving gain.",
        "tags": ["loss", "gain", "framing", "risk"],
        "challenge_keywords": ["fear", "hesitation"],
    },
]


@pytest.fixture
def data_file(tmp_path):
    """Write mock models to a temp JSON file and return its path."""
    path = tmp_path / "models.json"
    path.write_text(json.dumps(MOCK_MODELS), encoding="utf-8")
    return str(path)


# ---------------------------------------------------------------------------
# tokenize
# ---------------------------------------------------------------------------

def test_tokenize_basic():
    tokens = tokenize("pricing expensive high cost")
    assert "pricing" in tokens
    assert "expensive" in tokens
    assert "high" in tokens
    assert "cost" in tokens


def test_tokenize_filters_short_words():
    tokens = tokenize("no match xyzxyzxyz_no_match")
    # "no" (len 2) filtered; "xyzxyzxyz_no_match" kept as single token
    assert "no" not in tokens
    assert "xyzxyzxyz_no_match" in tokens


def test_tokenize_underscore_kept():
    tokens = tokenize("drop_off churn")
    assert "drop_off" in tokens
    assert "churn" in tokens


# ---------------------------------------------------------------------------
# load_models
# ---------------------------------------------------------------------------

def test_load_models(data_file):
    models = load_models(data_file)
    assert len(models) == 5
    assert models[0]["name"] == "Anchor Pricing"


def test_load_models_missing_file():
    with pytest.raises(FileNotFoundError):
        load_models("/nonexistent/path/models.json")


# ---------------------------------------------------------------------------
# search — single keyword
# ---------------------------------------------------------------------------

def test_search_single_keyword(data_file):
    models = load_models(data_file)
    results = search(models, "pricing", top=5)
    names = [m["name"] for _, m in results]
    assert "Anchor Pricing" in names


# ---------------------------------------------------------------------------
# search — multi keyword
# ---------------------------------------------------------------------------

def test_search_multi_keyword(data_file):
    models = load_models(data_file)
    results = search(models, "trust testimonials credibility", top=5)
    names = [m["name"] for _, m in results]
    assert "Social Proof" in names


def test_search_urgency(data_file):
    models = load_models(data_file)
    results = search(models, "urgency scarcity limited", top=5)
    names = [m["name"] for _, m in results]
    assert "Scarcity Effect" in names


def test_search_onboarding(data_file):
    models = load_models(data_file)
    results = search(models, "onboarding friction conversion", top=5)
    names = [m["name"] for _, m in results]
    assert "Activation Energy" in names


# ---------------------------------------------------------------------------
# search — no match (garbage query)
# ---------------------------------------------------------------------------

def test_search_no_match(data_file):
    models = load_models(data_file)
    results = search(models, "xyzxyzxyz_no_match", top=5)
    assert results == []


# ---------------------------------------------------------------------------
# search — category filter
# ---------------------------------------------------------------------------

def test_search_category_filter(data_file):
    models = load_models(data_file)
    results = search(models, "conversion", top=5, category="pricing")
    categories = [m["category"] for _, m in results]
    assert all(c == "pricing" for c in categories)


def test_search_category_filter_excludes_others(data_file):
    models = load_models(data_file)
    results = search(models, "trust", top=5, category="design")
    # Social Proof is persuasion, should not appear under design filter
    names = [m["name"] for _, m in results]
    assert "Social Proof" not in names


# ---------------------------------------------------------------------------
# top N results
# ---------------------------------------------------------------------------

def test_search_top_n(data_file):
    models = load_models(data_file)
    results = search(models, "conversion friction onboarding pricing scarcity", top=2)
    assert len(results) <= 2


# ---------------------------------------------------------------------------
# list_categories
# ---------------------------------------------------------------------------

def test_list_categories(data_file):
    models = load_models(data_file)
    output = list_categories(models)
    assert "pricing" in output
    assert "persuasion" in output
    assert "design" in output
    assert "foundational" in output
    assert "5 models" in output


# ---------------------------------------------------------------------------
# format_results
# ---------------------------------------------------------------------------

def test_format_results_empty():
    output = format_results([], "garbage", 72)
    assert "No models found" in output


def test_format_results_with_results(data_file):
    models = load_models(data_file)
    results = search(models, "pricing anchor", top=3)
    output = format_results(results, "pricing anchor", len(models))
    assert "Anchor Pricing" in output
    assert "pricing anchor" in output
