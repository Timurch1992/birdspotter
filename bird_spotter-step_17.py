# === Stage 17: Просмотр истории ===
# Project: BirdSpotter
import datetime


def format_species_history(species):
    """Возвращает компактное представление истории вида."""
    observation_count = len(species.observations)
    last_observation = species.last_observation
    last_observation_str = last_observation.strftime("%Y-%m-%d") if last_observation else "—"
    rarity = species.rarity
    family = species.family

    history = f"Вид: {species.name}\n"
    history += f"Семейство: {family}\n"
    history += f"Редкость: {rarity}\n"
    history += f"Наблюдений: {observation_count}\n"
    history += f"Последнее наблюдение: {last_observation_str}\n"
    return history


class Species:
    def __init__(self, name, family, rarity, last_observation):
        self.name = name
        self.family = family
        self.rarity = rarity
        self.last_observation = last_observation
        self.observations = []


def get_species_history(species):
    return format_species_history(species)


if __name__ == "__main__":
    sample_species = Species(
        name="Синица большая",
        family="Врановые",
        rarity="Обычный",
        last_observation=datetime.datetime(2023, 9, 15)
    )
    sample_species.observations = [
        datetime.datetime(2023, 9, 15),
        datetime.datetime(2023, 8, 20),
        datetime.datetime(2023, 7, 10),
    ]
    print(get_species_history(sample_species))
