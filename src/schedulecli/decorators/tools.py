"""Декораторы"""
import functools
from typing import Callable, Any
import logging
from time import perf_counter

logger = logging.getLogger("schedulecli")

def log_calls(func: Callable) -> Callable:
    """Логирует вызовы функций"""
    @functools.wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        parts = []
        if args:
            parts.append(str(args))
        if kwargs:
            parts.append(str(kwargs))
        if parts:
            logger.debug(f"Вызов '{func.__name__}' с аргументами {', '.join(parts)}")
        else:
            logger.debug(f"Вызов '{func.__name__}' без аргументов")
        result = func(*args, **kwargs)
        logger.debug(f"[LOG] Результат: {result}")
        return result

    return wrapper

def count_calls(func: Callable) -> Callable:
    """Считает количество вызовов функций"""
    @functools.wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        wrapper.call_count += 1
        result = func(*args, **kwargs)
        return result

    wrapper.call_count = 0
    return wrapper

def measure_time(func: Callable) -> Callable:
    """Измеряет время выполнения функции."""
    @functools.wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        start = perf_counter()
        result = func(*args, **kwargs)
        end = perf_counter()
        elapsed = end - start

        logger.debug(
            f"{func.__name__}: {elapsed:.6f} сек."
        )
        return result

    return wrapper

