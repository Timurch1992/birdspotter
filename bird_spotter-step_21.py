# === Stage 21: Аномальные значения ===
# Project: BirdSpotter
from statistics import mean, median, stdev, quantiles


def detect_outliers(records, field="count"):
    """Находит аномальные значения числового поля простым статистическим методом.

    Для каждого наблюдения проверяется, насколько текущая численность отличается
    от типичного уровня для вида (медиана по виду). Значения, отклоняющиеся от
    медианы более чем на два стандартных отклонения, считаются аномальными.
    """
    records = list(records)
    if not records:
        return []

    species = {}
    for record in records:
        key = record.get("species") or record.get("species_name")
        species.setdefault(key, []).append(record.get(field))

    anomalies = []
    for key, values in species.items():
        values = [v for v in values if v is not None]
        if len(values) < 3:
            continue

        median_value = median(values)
        try:
            std_dev = stdev(values)
        except StatisticsError:
            std_dev = 0

        if std_dev == 0:
            continue

        for record in records:
            if record.get("species") or record.get("species_name") != key:
                continue
            value = record.get(field)
            if value is None:
                continue
            if abs(value - median_value) > 2 * std_dev:
                anomalies.append({
                    "species": key,
                    "field": field,
                    "value": value,
                    "median": median_value,
                    "std_dev": std_dev,
                })

    return anomalies


def detect_outliers_by_quantile(records, field="count", threshold=0.5):
    """Находит аномально высокие значения через процентильный метод.

    Опирается на квантили распределения численности для каждого вида.
    Наблюдения, превышающие заданный процентиль, помечаются как аномальные.
    """
    records = list(records)
    if not records:
        return []

    species = {}
    for record in records:
        key = record.get("species") or record.get("species_name")
        species.setdefault(key, []).append(record.get(field))

    anomalies = []
    for key, values in species.items():
        values = sorted(v for v in values if v is not None)
        if len(values) < 2:
            continue

        upper_bound = quantiles(values, n=100)[int(threshold * 100)]
        for record in records:
            if record.get("species") or record.get("species_name") != key:
                continue
            value = record.get(field)
            if value is not None and value > upper_bound:
                anomalies.append({
                    "species": key,
                    "field": field,
                    "value": value,
                    "quantile": upper_bound,
                })

    return anomalies
