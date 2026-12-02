
"""
latency.py
"""

import time

from functools import wraps

import logging

logger = logging.getLogger(__name__)


def measure_latency(operation_name):

    def decorator(func):

        @wraps(func)
        def wrapper(*args, **kwargs):

            start = time.perf_counter()

            result = func(*args, **kwargs)

            duration = (
                time.perf_counter() - start
            ) * 1000

            logger.info(
                f"{operation_name} took "
                f"{duration:.2f} ms"
            )

            return result

        return wrapper

    return decorator