# === Stage 15: Статусы записей ===
# Project: BirdSpotter
import enum


class LifeCycleStatus(enum.Enum):
    """Статусы жизненного цикла вида наблюдения."""

    FIRST_SEEN = "first_seen"
    REGULAR = "regular"
    RARE = "rare"
    NOT_SEEN_FOR_A_WHILE = "not_seen_for_a_while"
    LOCALITY_LOST = "locality_lost"

    def __str__(self) -> str:
        return self.value


ALLOWED_TRANSITIONS: dict[LifeCycleStatus, set[LifeCycleStatus]] = {
    LifeCycleStatus.FIRST_SEEN: {
        LifeCycleStatus.REGULAR,
        LifeCycleStatus.RARE,
        LifeCycleStatus.NOT_SEEN_FOR_A_WHILE,
    },
    LifeCycleStatus.REGULAR: {
        LifeCycleStatus.REGULAR,
        LifeCycleStatus.RARE,
        LifeCycleStatus.NOT_SEEN_FOR_A_WHILE,
    },
    LifeCycleStatus.RARE: {
        LifeCycleStatus.RARE,
        LifeCycleStatus.NOT_SEEN_FOR_A_WHILE,
        LifeCycleStatus.LOCALITY_LOST,
    },
    LifeCycleStatus.NOT_SEEN_FOR_A_WHILE: {
        LifeCycleStatus.NOT_SEEN_FOR_A_WHILE,
        LifeCycleStatus.LOCALITY_LOST,
    },
    LifeCycleStatus.LOCALITY_LOST: {
        LifeCycleStatus.LOCALITY_LOST,
    },
}


def is_transition_allowed(current: LifeCycleStatus, next_status: LifeCycleStatus) -> bool:
    """Проверка, допустим ли переход из текущего статуса в указанный."""
    return next_status in ALLOWED_TRANSITIONS.get(current, set())
