"""Тестирование декораторов."""

import unittest
from unittest.mock import patch

from src.schedulecli import log_calls, count_calls, measure_time


class TestDecorators(unittest.TestCase):

    def test_log_calls_with_arguments(self):
        @log_calls
        def add(a, b):
            return a + b

        with self.assertLogs("schedulecli", level="DEBUG") as logs:
            result = add(2, b=3)

        self.assertEqual(result, 5)
        self.assertIn("Вызов 'add'", logs.output[0])
        self.assertIn("Результат: 5", logs.output[1])

    def test_log_calls_without_arguments(self):
        @log_calls
        def greet():
            return "Привет"

        with self.assertLogs("schedulecli", level="DEBUG") as logs:
            result = greet()

        self.assertEqual(result, "Привет")
        self.assertIn("без аргументов", logs.output[0])

    def test_count_calls(self):
        @count_calls
        def add(a, b):
            return a + b

        self.assertEqual(add.call_count, 0)
        self.assertEqual(add(2, 3), 5)
        add(4, 5)

        self.assertEqual(add.call_count, 2)

    def test_measure_time(self):
        @measure_time
        def add(a, b):
            return a + b

        with patch(
            "src.schedulecli.decorators.tools.perf_counter",
            side_effect=[10.0, 10.25]
        ):
            with self.assertLogs(
                "schedulecli", level="DEBUG"
            ) as logs:
                result = add(2, 3)

        self.assertEqual(result, 5)
        self.assertIn("0.250000 сек.", logs.output[0])

    def test_preserve_metadata(self):
        def example():
            """Описание функции."""

        for decorator in [log_calls, count_calls, measure_time]:
            decorated = decorator(example)

            self.assertEqual(decorated.__name__, "example")
            self.assertEqual(
                decorated.__doc__, "Описание функции."
            )

    def test_exception_propagation(self):
        def divide(a, b):
            return a / b

        for decorator in [log_calls, count_calls, measure_time]:
            decorated = decorator(divide)

            with self.assertRaises(ZeroDivisionError):
                decorated(1, 0)