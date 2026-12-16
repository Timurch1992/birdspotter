# === Stage 20: Скользящее среднее ===
# Project: BirdSpotter
from collections import defaultdict
from statistics import mean


def calculate_rolling_mean(observations, window=7):
    """
    Рассчитывает скользящее среднее по числовому показателю,
    связанному с «видом». Окно скользящего среднего по умолчанию — 7 дней.
    Возвращает список словарей с датой, значением и скользящим средним.

    :param observations: список кортежей (дата, вид, значение)
    :param window: размер окна скользящего среднего
    :return: список словарей с результатами расчёта скользящего среднего
    """
    if window < 1:
        raise ValueError("Размер окна должен быть не меньше 1")

    data = defaultdict(list)
    for date, bird_species, value in observations:
        data[bird_species].append((date, value))

    results = []
    for species, values in data.items():
        values.sort(key=lambda x: x[0])
        for i in range(len(values)):
            start = max(0, i - window + 1)
            window_values = values[start:i + 1]
            window_mean = mean([value for _, value in window_values])
            results.append({
                "date": values[i][0],
                "bird_species": species,
                "value": values[i][1],
                "rolling_mean": window_mean
            })

    return results
