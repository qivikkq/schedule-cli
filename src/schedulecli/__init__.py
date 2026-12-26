"""Пакет для управления и анализа расписания."""

from .factories import (
    create_category_filter,
    create_duration_filter,
    create_date_filter,
    create_pipeline
)
from .decorators import log_calls, count_calls, measure_time
from .analyzers import Schedule
from .pipeline import SchedulePipeline
from .logger import setup_logging

__version__ = "1.0.0"

__all__ = [
    "create_category_filter",
    "create_duration_filter",
    "create_date_filter",
    "create_pipeline",
    "log_calls",
    "count_calls",
    "measure_time",
    "Schedule",
    "SchedulePipeline",
    "setup_logging"
]