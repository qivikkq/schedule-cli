"""Интерфейс командной строки для управления расписанием."""

import argparse
import json
from pathlib import Path
import sys

from src.schedulecli import (
    Schedule,
    SchedulePipeline,
    create_category_filter,
    create_duration_filter,
    create_date_filter,
    setup_logging,
    __version__
)


def parse_args():
    """Обрабатывает аргументы командной строки."""
    parser = argparse.ArgumentParser(
        description="Система управления расписанием"
    )

    parser.add_argument("-i", "--input", required=True)
    parser.add_argument("-o", "--output", default="data/output.json")

    parser.add_argument(
        "-m", "--mode",
        choices=["process", "analyze", "stats"],
        default="process"
    )

    parser.add_argument("--category", type=str)
    parser.add_argument("--min-duration", type=int)
    parser.add_argument("--after-date", type=str)
    parser.add_argument("-v", "--verbose", action="store_true")

    return parser.parse_args()

def build_filters(args):
    """Создает фильтры на основе аргументов CLI."""
    filters = []

    if args.category is not None:
        filters.append(create_category_filter(args.category))

    if args.min_duration is not None:
        filters.append(create_duration_filter(args.min_duration))

    if args.after_date is not None:
        filters.append(create_date_filter(args.after_date))

    return filters

def main() -> int:
    """Запускает приложение."""
    args = parse_args()
    logger = setup_logging(Path("data/app.log"), args.verbose)

    logger.info(f"Запуск Schedule CLI v{__version__}")
    logger.debug(f"Аргументы: {args}")

    try:
        schedule = Schedule.from_json(Path(args.input))
    except OSError as error:
        logger.error(f"Ошибка чтения файла: {error}")
        return 1
    except (ValueError, UnicodeError) as error:
        logger.error(f"Ошибка формата данных: {error}")
        return 2

    logger.info(f"Загружено событий: {len(schedule)}")
    logger.info(f"Режим работы: {args.mode}")

    try:
        filters = build_filters(args)
        pipeline = SchedulePipeline(filters)

        events = pipeline.process(list(schedule))
        schedule = Schedule.from_events_list(events)

        logger.info(f"После фильтрации: {len(schedule)} событий")

        if not events:
            logger.warning("Список событий пуст")

        if args.mode == "process":
            result = events

        elif args.mode == "analyze":
            result = {
                "overlaps": schedule.find_overlaps(),
                "free_slots": schedule.find_free_slots()
            }

        else:
            result = {
                "total_events": len(schedule),
                "events_by_day": schedule.group_by_day(),
                "duration_by_category":
                    schedule.total_duration_by_category()
            }

    except (ValueError, TypeError, KeyError) as error:
        logger.error(f"Ошибка обработки данных: {error}")
        return 2

    try:
        output = Path(args.output)
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(
            json.dumps(result, ensure_ascii=False, indent=4),
            encoding="utf-8"
        )
    except OSError as error:
        logger.error(f"Ошибка сохранения результата: {error}")
        return 3

    logger.info(f"Результат сохранен в {output}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
