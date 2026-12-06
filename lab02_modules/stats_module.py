# Модуль із підпрограмами для статистичної обробки показників

import statistics


def get_average(data_dict):
    """Повертає середнє значення або None для порожнього словника."""
    if not data_dict:
        return None
    return statistics.mean(data_dict.values())


def get_min(data_dict):
    """Повертає мінімальне значення або None для порожнього словника."""
    if not data_dict:
        return None
    return min(data_dict.values())


def get_max(data_dict):
    """Повертає максимальне значення або None для порожнього словника."""
    if not data_dict:
        return None
    return max(data_dict.values())


def get_median(data_dict):
    """Повертає медіану або None для порожнього словника."""
    if not data_dict:
        return None
    return statistics.median(data_dict.values())


def find_jumps(data_dict, threshold):
    """Повертає словник {(мітка_1, мітка_2): різниця} для перепадів понад поріг."""
    measurements = list(data_dict.items())
    jumps = {}
    for i in range(len(measurements) - 1):
        time_1, value_1 = measurements[i]
        time_2, value_2 = measurements[i + 1]
        difference = abs(value_2 - value_1)
        if difference > threshold:
            jumps[(time_1, time_2)] = difference
    return jumps


def show_table(data_dict, title):
    """Виводить відформатовану таблицю значень заданого показника."""
    print(f"\n=== Таблиця показів: {title} ===")
    print(f"{'Мітка часу':<12} | {'Значення':>12}")
    print("-" * 27)
    for time_mark, value in data_dict.items():
        print(f"{time_mark:<12} | {value:>12.2f}")
