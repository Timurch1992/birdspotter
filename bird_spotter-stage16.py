# === Stage 16: История изменений ===
# Project: BirdSpotter
from datetime import datetime


class ObservationHistory:
    def __init__(self, observations=None):
        self.observations = observations or []

    def add(self, species_name, date, note):
        record = {
            'species': species_name,
            'date': date,
            'note': note,
        }
        self.observations.append(record)

    def count(self):
        return len(self.observations)

    def recent(self, limit=5):
        return self.observations[-limit:]


class Species:
    def __init__(self, name, family, rarity, last_observation):
        self.name = name
        self.family = family
        self.rarity = rarity
        self.last_observation = last_observation
        self.history = ObservationHistory()

    def add_observation(self, date, note):
        self.history.add(self.name, date, note)
        self.last_observation = date

    def get_history(self):
        return self.history.observations

    def get_recent_history(self, limit=5):
        return self.history.recent(limit)

    def summary(self):
        return (
            f"Вид: {self.name}, Семейство: {self.family}, "
            f"Редкость: {self.rarity}, "
            f"Последнее наблюдение: {self.last_observation}, "
            f"Историй наблюдений: {self.history.count()}"
        )


def create_species(name, family, rarity, last_observation):
    return Species(name, family, rarity, last_observation)


def add_observation(species, date, note):
    species.add_observation(date, note)


def get_history(species):
    return species.get_history()


def get_recent_history(species, limit=5):
    return species.get_recent_history(limit)


def print_summary(species):
    print(species.summary())


if __name__ == '__main__':
    sparrow = create_species('Воробей', 'Врановые', 'Обычный', '2024-01-15')
    add_observation(sparrow, '2024-02-01', 'Наблюдение у кормушки')
    add_observation(sparrow, '2024-02-10', 'Гнездование в парке')
    print_summary(sparrow)
    print(f"Количество историй: {sparrow.history.count()}")
    for record in sparrow.get_recent_history(2):
        print(f"  {record['date']}: {record['note']}")
