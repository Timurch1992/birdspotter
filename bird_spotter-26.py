# === Stage 26: Прогноз сроков ===
# Project: BirdSpotter
from dataclasses import dataclass, field
from typing import List, Optional
import statistics


@dataclass
class Interval:
    start: int
    end: int

    @property
    def length(self) -> int:
        return self.end - self.start


@dataclass
class Prediction:
    species_id: int
    next_observation_date: int
    confidence: float


def median_absolute_deviation(values: List[float]) -> float:
    if not values:
        return 0.0
    ordered = sorted(values)
    median = statistics.median(ordered)
    deviations = [abs(value - median) for value in ordered]
    return statistics.median(deviations)


def predict_next_occurrence(
    species_id: int,
    intervals: List[Interval],
    default_confidence: float = 0.75
) -> Optional[Prediction]:
    if not intervals:
        return None

    lengths = [interval.length for interval in intervals if interval.length > 0]

    if not lengths:
        return None

    median_length = statistics.median(lengths)
    mad = median_absolute_deviation(lengths)

    spread = mad if mad > 0 else (max(lengths) - min(lengths)) / 2 if lengths else 0
    adjusted_spread = max(spread, 1)

    last_end = max(interval.end for interval in intervals)

    center = median_length
    lower_bound = max(center - adjusted_spread, 1)
    upper_bound = min(center + adjusted_spread, max(lengths))

    next_observation_date = last_end + int(center)

    confidence = default_confidence * (1 - (adjusted_spread / (max(lengths) + 1)))
    confidence = max(0.3, min(0.95, confidence))

    return Prediction(
        species_id=species_id,
        next_observation_date=next_observation_date,
        confidence=confidence
    )


def forecast_window(
    species_id: int,
    intervals: List[Interval],
    days_ahead: int = 30
) -> List[Prediction]:
    if not intervals:
        return []

    predictions = []
    current_date = max(interval.end for interval in intervals)

    for step in range(days_ahead):
        prediction = predict_next_occurrence(species_id, intervals)
        if prediction is None:
            break
        predictions.append(prediction)
        current_date = prediction.next_observation_date

    return predictions
