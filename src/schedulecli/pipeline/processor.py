"""Конвейер обработки событий расписания."""

from typing import Callable, Iterator

from ..analyzers import Schedule
from ..factories import create_pipeline
from ..decorators import log_calls, count_calls, measure_time


class SchedulePipeline:
    """Конвейер последовательной обработки событий."""

    def __init__(self, filters: list[Callable]):
        self._filters = filters

    def __len__(self) -> int:
        return len(self._filters)

    def __iter__(self) -> Iterator[Callable]:
        return iter(self._filters)

    @count_calls
    @log_calls
    @measure_time
    def process(self, events: list[dict]) -> list[dict]:
        """Применяет фильтры и сортирует события."""
        pipeline = create_pipeline(self._filters)
        result = pipeline(events)
        return Schedule(result).sort_events()