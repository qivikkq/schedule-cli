"""Измерение времени выполнения функций."""

from timeit import timeit
from pathlib import Path

from src.schedulecli import Schedule, create_category_filter


def main():
    schedule = Schedule.from_json(Path("data/schedule.json"))
    events = list(schedule)

    filt = create_category_filter("учёба")

    filter_time = timeit(
        lambda: filt(events), number=1000
    )

    overlaps_time = timeit(
        schedule.find_overlaps, number=1000
    )

    print(f"Фильтрация: {filter_time:.9f} сек.")
    print(f"Поиск пересечений: {overlaps_time:.9f} сек.")


if __name__ == "__main__":
    main()