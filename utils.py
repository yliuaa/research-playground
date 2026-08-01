"""Shared settings for main.py/train.py: repo paths and .env loading.

Methods that call a model should read their own env vars directly (model
name, base URL, API key), the way `methods/dummy_method.py`'s real
counterpart would — this module only guarantees a root .env file is
loaded once before any of them run, and centralizes the paths the
entry points need.
"""

from __future__ import annotations

from pathlib import Path

from dotenv import load_dotenv

PROJECT_ROOT = Path(__file__).resolve().parent
BENCHMARK_RAW = PROJECT_ROOT / "benchmark" / "raw"
BENCHMARK_PROCESSED = PROJECT_ROOT / "benchmark" / "processed"
EXPLORATIONS_OUTPUTS = PROJECT_ROOT / "explorations" / "outputs"
EXPERIMENTS_OUTPUTS = PROJECT_ROOT / "experiments" / "outputs"

load_dotenv(PROJECT_ROOT / ".env")
