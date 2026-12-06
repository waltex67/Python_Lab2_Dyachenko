# Відкриває доступ до функцій статистичного модуля через пакет sensors

from .stats_module import (
    get_average,
    get_min,
    get_max,
    get_median,
    find_jumps,
    show_table,
)

__all__ = [
    "get_average",
    "get_min",
    "get_max",
    "get_median",
    "find_jumps",
    "show_table",
]
