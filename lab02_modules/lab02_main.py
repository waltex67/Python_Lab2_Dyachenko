# Основна програма для обробки показників системи "розумний будинок"

import math
import stats_module as sm


def parse_input(input_str):
    """Перетворює рядок на список дійсних чисел або повідомляє про помилку."""
    if not input_str.strip():
        raise ValueError("не введено жодного значення.")

    values = []
    for text in input_str.split():
        try:
            value = float(text)
        except ValueError:
            raise ValueError(f"значення '{text}' не є числом.") from None
        if not math.isfinite(value):
            raise ValueError(f"значення '{text}' має бути скінченним числом.")
        values.append(value)
    return values


def create_data_dict(temp_list, hum_list, pres_list):
    """Формує вкладений словник даних з мітками часу T1, T2, ..."""
    if not temp_list or not hum_list or not pres_list:
        raise ValueError("кожен рядок має містити хоча б одне вимірювання.")
    if not (len(temp_list) == len(hum_list) == len(pres_list)):
        raise ValueError("кількість значень температури, вологості та тиску не збігається.")

    data = {"temperature": {}, "humidity": {}, "pressure": {}}
    for i in range(len(temp_list)):
        time_mark = f"T{i + 1}"
        data["temperature"][time_mark] = temp_list[i]
        data["humidity"][time_mark] = hum_list[i]
        data["pressure"][time_mark] = pres_list[i]
    return data


def process_measurements(title, data_dict, threshold):
    """Виводить таблицю, статистику та різкі перепади заданого показника."""
    sm.show_table(data_dict, title)
    if not data_dict:
        print("Немає даних для аналізу.")
        return

    print(f"\nСереднє значення: {sm.get_average(data_dict):.2f}")
    print(f"Мінімум: {sm.get_min(data_dict):.2f}")
    print(f"Максимум: {sm.get_max(data_dict):.2f}")
    print(f"Медіана: {sm.get_median(data_dict):.2f}")

    jumps = sm.find_jumps(data_dict, threshold)
    if jumps:
        print(f"Різкі перепади (понад {threshold}):")
        for (time_1, time_2), difference in jumps.items():
            print(f"  між {time_1} → {time_2}: {difference:.2f}")
    else:
        print(f"Різких перепадів понад {threshold} не виявлено.")


def main():
    print("=== Обробка показів системи 'Розумний будинок' ===")
    try:
        temp_input = input("Введіть температури (°C): ")
        hum_input = input("Введіть вологість (%): ")
        pres_input = input("Введіть тиск (Па): ")

        temp_list = parse_input(temp_input)
        hum_list = parse_input(hum_input)
        pres_list = parse_input(pres_input)
        data = create_data_dict(temp_list, hum_list, pres_list)
    except ValueError as error:
        print(f"\nПомилка: {error}")
        return
    except EOFError:
        print("\nПомилка: введення перервано. Потрібно ввести три рядки даних.")
        return

    process_measurements("Температура (°C)", data["temperature"], 7)
    process_measurements("Вологість (%)", data["humidity"], 20)
    process_measurements("Тиск (Па)", data["pressure"], 5000)
    print("\n=== Кінець аналізу ===")


if __name__ == "__main__":
    main()
