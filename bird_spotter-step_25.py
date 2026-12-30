# === Stage 25: Текстовая гистограмма ===
# Project: BirdSpotter
def render_rarity_histogram(observations, symbol='█', label='Редкость'):
    """
    Строит текстовую гистограмму распределения значений поля «редкость».

    Значения редкости: 1 (очень редкий) -> 5 (очень обычный).
    Для каждого уровня считаем количество наблюдений и рисуем столбец из
    символов-блоков. Возвращает строку-отчёт.
    """
    counts = {1: 0, 2: 0, 3: 0, 4: 0, 5: 0}
    for obs in observations:
        rarity = obs.get('rarity')
        if rarity in counts:
            counts[rarity] += 1

    max_count = max(counts.values()) if counts else 1
    if max_count == 0:
        return f'{label}:\n' + ' '.join(f'{symbol} x0' for _ in range(5))

    lines = [f'{label}:']
    for level in range(1, 6):
        bar = symbol * (counts[level] // max_count)
        lines.append(f'  {level} {bar} {counts[level]}')
    return '\n'.join(lines)
