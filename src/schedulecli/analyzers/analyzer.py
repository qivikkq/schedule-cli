"""Хранение, обработка и анализ событий расписания."""
from typing import Callable, Iterator
import json
from pathlib import Path
from datetime import datetime, timedelta

class Schedule:
    """Класс для хранения и анализа расписания."""

    def __init__(self, events: list[dict]):
        self._events = events

    def __len__(self) -> int:
        return len(self._events)

    def __str__(self) -> str:
        return ", ".join([event["title"] for event in self._events])

    def __iter__(self) -> Iterator[dict]:
        return iter(self._events)

    def __call__(self, filt: Callable) -> list[dict]:
        return filt(self._events)

    @classmethod
    def from_events_list(cls, events: list[dict]) -> "Schedule":
        """Создает расписание из списка событий."""
        return cls(events)

    @classmethod
    def from_json(cls, path: Path) -> "Schedule":
        """Создает расписание из JSON-файла."""
        text = path.read_text(encoding="utf-8")
        events = json.loads(text)

        if not isinstance(events, list):
            raise ValueError("JSON-файл должен содержать список событий")

        return cls(events)

    def group_by_day(self) -> dict[str, list[dict]]:
        """Группирует события по датам."""
        result = {}
        for event in self._events:
            if event["date"] not in result:
                result[event["date"]] = []

            result[event["date"]].append(event)
        return result

    def total_duration_by_category(self) -> dict[str, int]:
        """Подсчитывает длительность событий по категориям."""
        result = {}
        for event in self._events:
            if event["category"] not in result:
                result[event["category"]] = 0

            result[event["category"]] += event["duration"]
        return result

    def sort_events(self) -> list[dict]:
        """Сортирует события по дате и времени."""
        return sorted(
            self._events,
            key=lambda event: (event["date"], event["time"])
        )

    def find_overlaps(self) -> list[tuple[dict, dict]]:
        """Находит пересекающиеся события."""
        events = self.sort_events()
        result = []

        for i in range(len(events)):
            event1 = events[i]
            start1 = datetime.fromisoformat(
                event1["date"] + " " + event1["time"]
            )
            end1 = start1 + timedelta(minutes=event1["duration"])

            for j in range(i + 1, len(events)):
                event2 = events[j]
                start2 = datetime.fromisoformat(
                    event2["date"] + " " + event2["time"]
                )

                if end1 <= start2:
                    break

                result.append((event1, event2))

        return result

    def find_free_slots(self) -> list[dict]:
        """Находит свободные промежутки между событиями."""
        result = []
        groups = self.group_by_day()

        for date, events in groups.items():
            events = sorted(events, key=lambda event: event["time"])

            first_event = events[0]
            start = datetime.fromisoformat(
                date + " " + first_event["time"]
            )
            current_end = start + timedelta(
                minutes=first_event["duration"]
            )

            for event in events[1:]:
                start = datetime.fromisoformat(
                    date + " " + event["time"]
                )
                end = start + timedelta(minutes=event["duration"])

                if current_end < start:
                    result.append({
                        "date": date,
                        "start": current_end.strftime("%H:%M"),
                        "end": start.strftime("%H:%M"),
                        "duration": int(
                            (start - current_end).total_seconds() / 60
                        )
                    })

                current_end = max(current_end, end)

        return result

