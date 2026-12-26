"""Тестирование фабрик фильтров."""

import unittest
from copy import deepcopy

from src.schedulecli import (
    create_category_filter,
    create_duration_filter,
    create_date_filter,
    create_pipeline
)


class TestFactories(unittest.TestCase):

    def setUp(self):
        self.events = [
            {"category": "учёба", "duration": 90,
             "date": "2026-12-28"},
            {"category": "спорт", "duration": 60,
             "date": "2026-12-29"},
            {"category": "учёба", "duration": 30,
             "date": "2026-12-30"}
        ]

    # Фильтрация по категории

    def test_category_filter(self):
        filt = create_category_filter("учёба")
        self.assertEqual(
            filt(self.events),
            [self.events[0], self.events[2]]
        )

    def test_category_empty_input(self):
        filt = create_category_filter("учёба")
        self.assertEqual(filt([]), [])

    def test_category_no_matches(self):
        filt = create_category_filter("работа")
        self.assertEqual(filt(self.events), [])

    def test_category_all_match(self):
        events = [self.events[0], self.events[2]]
        filt = create_category_filter("учёба")
        self.assertEqual(filt(events), events)

    # Фильтрация по длительности

    def test_duration_filter(self):
        filt = create_duration_filter(60)
        self.assertEqual(filt(self.events), self.events[:2])

    def test_duration_empty_input(self):
        filt = create_duration_filter(60)
        self.assertEqual(filt([]), [])

    def test_duration_no_matches(self):
        filt = create_duration_filter(200)
        self.assertEqual(filt(self.events), [])

    def test_duration_all_match(self):
        filt = create_duration_filter(30)
        self.assertEqual(filt(self.events), self.events)

    # Фильтрация по дате

    def test_date_filter(self):
        filt = create_date_filter("2026-12-29")
        self.assertEqual(filt(self.events), self.events[1:])

    def test_date_empty_input(self):
        filt = create_date_filter("2026-12-29")
        self.assertEqual(filt([]), [])

    def test_date_no_matches(self):
        filt = create_date_filter("2027-01-01")
        self.assertEqual(filt(self.events), [])

    def test_date_all_match(self):
        filt = create_date_filter("2026-12-28")
        self.assertEqual(filt(self.events), self.events)

    # Фабрика конвейера

    def test_create_pipeline(self):
        pipeline = create_pipeline([
            create_category_filter("учёба"),
            create_duration_filter(60)
        ])
        self.assertEqual(pipeline(self.events), [self.events[0]])

    def test_pipeline_no_filters(self):
        pipeline = create_pipeline([])
        self.assertEqual(pipeline(self.events), self.events)

    def test_pipeline_empty_input(self):
        pipeline = create_pipeline([
            create_duration_filter(60)
        ])
        self.assertEqual(pipeline([]), [])

    def test_pipeline_no_matches(self):
        pipeline = create_pipeline([
            create_category_filter("учёба"),
            create_duration_filter(200)
        ])
        self.assertEqual(pipeline(self.events), [])

    def test_pipeline_order(self):
        pipeline = create_pipeline([
            create_category_filter("спорт"),
            lambda events: events[:1]
        ])
        self.assertEqual(pipeline(self.events), [self.events[1]])

    def test_input_not_modified(self):
        original = deepcopy(self.events)

        pipeline = create_pipeline([
            create_category_filter("учёба"),
            create_duration_filter(60)
        ])
        pipeline(self.events)

        self.assertEqual(self.events, original)