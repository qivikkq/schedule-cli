"""Тестирование конвейера обработки расписания."""

import unittest

from src.schedulecli import (
    SchedulePipeline,
    create_category_filter,
    create_duration_filter
)


class TestSchedulePipeline(unittest.TestCase):

    def setUp(self):
        self.events = [
            {"category": "учёба", "duration": 90,
             "date": "2026-12-28", "time": "14:00"},
            {"category": "спорт", "duration": 45,
             "date": "2026-12-28", "time": "11:00"},
            {"category": "учёба", "duration": 60,
             "date": "2026-12-28", "time": "10:00"}
        ]

        self.filters = [
            create_category_filter("учёба"),
            create_duration_filter(60)
        ]

        self.pipeline = SchedulePipeline(self.filters)

    def test_process(self):
        self.assertEqual(
            self.pipeline.process(self.events),
            [self.events[2], self.events[0]]
        )

    def test_no_filters(self):
        pipeline = SchedulePipeline([])

        self.assertEqual(
            pipeline.process(self.events),
            [self.events[2], self.events[1], self.events[0]]
        )

    def test_empty_input(self):
        self.assertEqual(self.pipeline.process([]), [])

    def test_all_filtered_out(self):
        pipeline = SchedulePipeline([
            create_duration_filter(200)
        ])

        self.assertEqual(pipeline.process(self.events), [])

    def test_len(self):
        self.assertEqual(len(self.pipeline), 2)

    def test_iter(self):
        self.assertEqual(list(self.pipeline), self.filters)