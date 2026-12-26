"""Тестирование класса-анализатора расписания."""

import unittest
import json
from pathlib import Path
from tempfile import TemporaryDirectory

from src.schedulecli import Schedule, create_category_filter


class TestSchedule(unittest.TestCase):

    def setUp(self):
        self.lecture = {
            "title": "Лекция",
            "date": "2026-12-28",
            "time": "10:00",
            "duration": 90,
            "category": "учёба"
        }

        self.seminar = {
            "title": "Семинар",
            "date": "2026-12-28",
            "time": "11:00",
            "duration": 60,
            "category": "учёба"
        }

        self.training = {
            "title": "Тренировка",
            "date": "2026-12-28",
            "time": "14:00",
            "duration": 60,
            "category": "спорт"
        }

        self.meeting = {
            "title": "Встреча",
            "date": "2026-12-29",
            "time": "10:00",
            "duration": 60,
            "category": "работа"
        }

        self.events = [
            self.meeting,
            self.training,
            self.lecture,
            self.seminar
        ]

        self.schedule = Schedule(self.events)

    # Магические методы

    def test_len(self):
        self.assertEqual(len(self.schedule), 4)

    def test_str(self):
        self.assertEqual(
            str(self.schedule),
            "Встреча, Тренировка, Лекция, Семинар"
        )

    def test_iter(self):
        self.assertEqual(list(self.schedule), self.events)

    def test_call(self):
        filt = create_category_filter("учёба")
        self.assertEqual(
            self.schedule(filt),
            [self.lecture, self.seminar]
        )

    # Альтернативные конструкторы

    def test_from_events_list(self):
        schedule = Schedule.from_events_list(self.events)
        self.assertIsInstance(schedule, Schedule)
        self.assertEqual(list(schedule), self.events)

    def test_from_json(self):
        with TemporaryDirectory() as directory:
            path = Path(directory) / "schedule.json"
            path.write_text(
                json.dumps(self.events, ensure_ascii=False),
                encoding="utf-8"
            )

            schedule = Schedule.from_json(path)
            self.assertEqual(list(schedule), self.events)

    def test_file_not_found(self):
        with TemporaryDirectory() as directory:
            path = Path(directory) / "missing.json"

            with self.assertRaises(FileNotFoundError):
                Schedule.from_json(path)

    def test_invalid_json(self):
        with TemporaryDirectory() as directory:
            path = Path(directory) / "invalid.json"
            path.write_text("invalid json", encoding="utf-8")

            with self.assertRaises(json.JSONDecodeError):
                Schedule.from_json(path)

    # Статистика и сортировка

    def test_group_by_day(self):
        self.assertEqual(
            self.schedule.group_by_day(),
            {
                "2026-12-28": [
                    self.training, self.lecture, self.seminar
                ],
                "2026-12-29": [self.meeting]
            }
        )

    def test_total_duration_by_category(self):
        self.assertEqual(
            self.schedule.total_duration_by_category(),
            {"учёба": 150, "спорт": 60, "работа": 60}
        )

    def test_sort_events(self):
        self.assertEqual(
            self.schedule.sort_events(),
            [
                self.lecture,
                self.seminar,
                self.training,
                self.meeting
            ]
        )

    # Пересечения событий

    def test_find_overlaps(self):
        self.assertEqual(
            self.schedule.find_overlaps(),
            [(self.lecture, self.seminar)]
        )

    def test_no_overlaps(self):
        schedule = Schedule([self.lecture, self.training])
        self.assertEqual(schedule.find_overlaps(), [])

    def test_touching_events(self):
        seminar = {**self.seminar, "time": "11:30"}
        schedule = Schedule([self.lecture, seminar])

        self.assertEqual(schedule.find_overlaps(), [])

    def test_multiple_overlaps(self):
        lecture = {**self.lecture, "duration": 300}

        schedule = Schedule([
            lecture, self.seminar, self.training
        ])

        self.assertEqual(
            schedule.find_overlaps(),
            [
                (lecture, self.seminar),
                (lecture, self.training)
            ]
        )

    # Свободные промежутки

    def test_find_free_slots(self):
        self.assertEqual(
            self.schedule.find_free_slots(),
            [{
                "date": "2026-12-28",
                "start": "12:00",
                "end": "14:00",
                "duration": 120
            }]
        )

    def test_no_free_slots(self):
        lecture = {**self.lecture, "duration": 240}

        schedule = Schedule([
            lecture, self.seminar, self.training
        ])

        self.assertEqual(schedule.find_free_slots(), [])

    def test_single_event(self):
        schedule = Schedule([self.lecture])

        self.assertEqual(schedule.find_overlaps(), [])
        self.assertEqual(schedule.find_free_slots(), [])

    # Пустое расписание

    def test_empty_schedule(self):
        schedule = Schedule([])

        self.assertEqual(len(schedule), 0)
        self.assertEqual(str(schedule), "")
        self.assertEqual(list(schedule), [])
        self.assertEqual(schedule.group_by_day(), {})
        self.assertEqual(schedule.total_duration_by_category(), {})
        self.assertEqual(schedule.sort_events(), [])
        self.assertEqual(schedule.find_overlaps(), [])
        self.assertEqual(schedule.find_free_slots(), [])