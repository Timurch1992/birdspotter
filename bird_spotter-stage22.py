# === Stage 22: Список видов ===
# Project: BirdSpotter
def unique_species_for_period(observations, start_date, end_date):
    """Возвращает список видов, наблюдавшихся в указанный период, без повторов.

    Порядок следования видов определяется их первым появлением в списке
    наблюдений внутри периода. Считаются только виды, у которых есть хотя бы
    одно наблюдение с датой, попадающей в границы периода (включительно).
    """
    from datetime import date
    from collections import OrderedDict

    def parse_date(value):
        if isinstance(value, date):
            return value
        if isinstance(value, str):
            return date.fromisoformat(value.strip())
        if value is None:
            return None
        return date.fromisoformat(str(value).strip())

    def species_name(observation):
        return observation.get("species", {}).get("name")

    ordered = OrderedDict()
    for observation in observations:
        observation_date = parse_date(observation.get("date"))
        if observation_date is None or observation_date < start_date or observation_date > end_date:
            continue
        name = species_name(observation)
        if name is None:
            continue
        if name not in ordered:
            ordered[name] = True
    return list(ordered.keys())


def unique_species_for_period_by_family(observations, start_date, end_date):
    """Возвращает список видов за период без повторов, отсортированный по фамилиям.

    Порядок следования определяется фамилией вида: сначала по алфавиту фамилия,
    затем по первому появлению внутри фамилии. Повторы учитываются так же, как
    и в функции unique_species_for_period.
    """
    from datetime import date
    from collections import OrderedDict

    def parse_date(value):
        if isinstance(value, date):
            return value
        if isinstance(value, str):
            return date.fromisoformat(value.strip())
        if value is None:
            return None
        return date.fromisoformat(str(value).strip())

    def species_record(observation):
        info = observation.get("species", {})
        return info.get("family"), info.get("name")

    grouped = OrderedDict()
    for observation in observations:
        observation_date = parse_date(observation.get("date"))
        if observation_date is None or observation_date < start_date or observation_date > end_date:
            continue
        family, name = species_record(observation)
        if name is None or family is None:
            continue
        if family not in grouped:
            grouped[family] = OrderedDict()
        if name not in grouped[family]:
            grouped[family][name] = True
    result = []
    for family in sorted(grouped.keys()):
        result.extend(grouped[family].keys())
    return result
