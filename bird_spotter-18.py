# === Stage 18: Недельный отчёт ===
# Project: BirdSpotter
from datetime import datetime
from collections import Counter


def _season_for(date):
    month = date.month
    if month in (12, 1, 2):
        return "Зима"
    if month in (3, 4, 5):
        return "Весна"
    if month in (6, 7, 8):
        return "Лето"
    return "Осень"


def _group_by_week(records, reference_date):
    weeks = {}
    for record in records:
        week_start = (record["date"].date() - datetime.timedelta(weeks=record["date"].weekday())).date()
        weeks.setdefault(week_start, []).append(record)
    ordered = sorted(weeks.keys())
    return [weeks[day] for day in ordered], ordered


def weekly_report(records, reference_date=None):
    if reference_date is None:
        reference_date = datetime.now()
    grouped, week_starts = _group_by_week(records, reference_date)
    lines = []
    lines.append("Недельный отчёт")
    lines.append("=" * 60)
    for index, week_start in enumerate(week_starts, start=1):
        week_records = grouped[index - 1]
        species_counter = Counter(r["species"] for r in week_records)
        lines.append("")
        lines.append(f"Неделя {index}: {week_start} — {week_start + datetime.timedelta(days=6)}")
        lines.append(f"Всего наблюдений: {len(week_records)}")
        lines.append(f"Уникальных видов: {len(species_counter)}")
        lines.append("")
        lines.append(f"  {'#':<3} {'Вид':<20} {'Наб.':<6} {'Сезоны':<12}")
        lines.append(f"  {'-' * 3} {'-' * 20} {'-' * 6} {'-' * 12}")
        for rank, (species, count) in enumerate(species_counter.most_common(), start=1):
            seasons = sorted({_season_for(r["date"]) for r in week_records if r["species"] == species})
            species_display = species[:20]
            lines.append(f"  {rank:<3} {species_display:<20} {count:<6} {', '.join(seasons):<12}")
        lines.append("-" * 60)
    return "\n".join(lines)


if __name__ == "__main__":
    sample = [
        {"species": "Снегирь", "date": datetime(2024, 1, 15, 9, 30), "count": 3},
        {"species": "Снегирь", "date": datetime(2024, 1, 22, 10, 0), "count": 2},
        {"species": "Воробей", "date": datetime(2024, 1, 20, 8, 0), "count": 5},
        {"species": "Сорока", "date": datetime(2024, 2, 5, 12, 0), "count": 1},
        {"species": "Воробей", "date": datetime(2024, 2, 10, 7, 30), "count": 4},
    ]
    print(weekly_report(sample, reference_date=datetime(2024, 2, 12)))
