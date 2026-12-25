# === Stage 23: Серии по дням ===
# Project: BirdSpotter
from datetime import date, timedelta


def _to_date(value):
    if isinstance(value, date):
        return value
    if isinstance(value, str):
        return date.fromisoformat(value)
    raise TypeError("Ожидался объект date или строка в формате ГГГГ-ММ-ДД")


def run_streaks(records, kind="вид"):
    last_day = None
    active = False
    current = None
    streaks = []
    for record in records:
        if record.get(kind) is None:
            continue
        day = _to_date(record["дата"])
        if not active and day == last_day:
            active = True
            current = record
        elif not active and day != last_day:
            if active:
                streaks.append(current)
            active = True
            current = record
            last_day = day
        elif active and day == last_day:
            continue
        elif active and day == last_day + timedelta(days=1):
            continue
        else:
            streaks.append(current)
            active = True
            current = record
            last_day = day
    if active:
        streaks.append(current)
    return streaks


def summarize_streaks(records, kind="вид"):
    result = {"длительность": [], "количество": []}
    for streak in run_streaks(records, kind):
        length = 1
        day = _to_date(streak["дата"])
        for other in records:
            if other.get(kind) is None:
                continue
            if other is streak:
                continue
            other_day = _to_date(other["дата"])
            if other_day == day + timedelta(days=length):
                length += 1
        result["длительность"].append(length)
        result["количество"].append(length)
    return result


def longest_streak(records, kind="вид"):
    return max(run_streaks(records, kind), key=lambda item: _to_date(item["дата"])) if run_streaks(records, kind) else None


def streak_count(records, kind="вид"):
    return len(run_streaks(records, kind))


def average_streak(records, kind="вид"):
    summary = summarize_streaks(records, kind)
    return sum(summary["количество"]) / len(summary["количество"]) if summary["количество"] else 0.0
