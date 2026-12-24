"""Фабрики функций"""
from typing import Callable

def create_category_filter(category: str) -> Callable:
    """Создает фильтр событий по категории"""
    def category_filter(events: list[dict]) -> list[dict]:
        return [event for event in events if event["category"] == category]

    return category_filter

def create_duration_filter(min_duration: int) -> Callable:
    """Создает фильтр событий по длительности"""
    def duration_filter(events: list[dict]) -> list[dict]:
        return [event for event in events if event["duration"] >= min_duration]

    return duration_filter

def create_date_filter(after_date: str) -> Callable:
    """Создает фильтр событий по дате"""
    def date_filter(events: list[dict]) -> list[dict]:
        return [event for event in events if event["date"] >= after_date]

    return date_filter

def create_pipeline(filters: list[Callable]) -> Callable:
    """Применяет к событиям функции из списка слева направо"""
    def pipeline(events: list[dict]) -> list[dict]:
        result = events
        for filt in filters:
            result = filt(result)
        return result

    return pipeline