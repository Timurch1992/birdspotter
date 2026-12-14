# === Stage 19: Месячный отчёт ===
# Project: BirdSpotter
from collections import defaultdict
from datetime import datetime


class MonthlyReport:
    def __init__(self, observations, reference=None):
        self.observations = observations
        self.reference = reference

    @property
    def current_month(self):
        return self.observations[0].date if self.observations else None

    def group_by_species(self):
        counts = defaultdict(int)
        for obs in self.observations:
            counts[obs.species.name] += 1
        return counts

    def group_by_location(self):
        counts = defaultdict(int)
        for obs in self.observations:
            counts[obs.location.name] += 1
        return counts

    def group_by_abundance(self):
        buckets = defaultdict(int)
        for obs in self.observations:
            if obs.abundance == 1:
                buckets["единичные"] += 1
            elif obs.abundance <= 5:
                buckets["небольшие группы"] += 1
            elif obs.abundance <= 20:
                buckets["крупные группы"] += 1
            else:
                buckets["стаи"] += 1
        return buckets

    def group_by_season(self):
        months = {
            (12, 1, 2): "весна",
            (3, 4, 5): "лето",
            (6, 7, 8): "осень",
            (9, 10, 11): "зима",
        }
        seasons = defaultdict(int)
        for obs in self.observations:
            season = months.get(obs.date.month, "неизвестно")
            seasons[season] += 1
        return seasons

    def summary(self):
        total = len(self.observations)
        distinct_species = len({obs.species.name for obs in self.observations})
        return {
            "наблюдений": total,
            "видов": distinct_species,
            "мест": len({obs.location.name for obs in self.observations}),
        }

    def compare(self):
        if not self.reference:
            return None
        current = self.summary()
        previous = self.reference.summary()
        diff = {
            key: current[key] - previous[key]
            for key in current
            if key in previous
        }
        return {**current, **diff}


def build_monthly_report(observations, reference=None):
    return MonthlyReport(observations, reference)
