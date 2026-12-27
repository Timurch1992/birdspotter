# === Stage 24: Топ записей ===
# Project: BirdSpotter
import csv
import os
import sys
from collections import Counter


DEFAULT_DB = os.path.join(os.path.dirname(os.path.abspath(__file__)), "bird_db.csv")


def load_records(db_path=DEFAULT_DB):
    if not os.path.exists(db_path):
        return []
    records = []
    with open(db_path, "r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            records.append(row)
    return records


def normalize_count(value):
    if value is None:
        return 0
    text = str(value).strip()
    try:
        if "-" in text:
            return 0
        return int(text)
    except ValueError:
        try:
            return int(float(text))
        except ValueError:
            return 0


def top_species(records, field, limit=5):
    counter = Counter()
    for record in records:
        if field not in record:
            continue
        value = record.get(field)
        if value is None:
            continue
        if field == "count":
            counter[value] += 1
        else:
            counter[value] += 1
    ranked = counter.most_common(limit)
    return [item for item in ranked]


def format_result(records, field, limit=5):
    rows = top_species(records, field, limit)
    lines = ["Топ-{0} по полю '{1}'".format(limit, field)]
    if not rows:
        lines.append("Записей не найдено")
        return "\n".join(lines)
    lines.append("{0:<12} {1:>6}".format("Вид", "Частота"))
    lines.append("-" * 20)
    for species, freq in rows:
        lines.append("{0:<12} {1:>6}".format(species, freq))
    return "\n".join(lines)


def main():
    db_path = sys.argv[1] if len(sys.argv) > 1 else DEFAULT_DB
    field = sys.argv[2] if len(sys.argv) > 2 else "name"
    limit = int(sys.argv[3]) if len(sys.argv) > 3 else 5
    records = load_records(db_path)
    print(format_result(records, field, limit))


if __name__ == "__main__":
    main()
