"""Device-independent input intents and their resolved game command."""

from dataclasses import dataclass
from enum import Enum, auto
from typing import Iterable, Tuple


Movement = Tuple[float, float]


class InputIntent(Enum):
    """An abstract action requested by the player."""

    MOVE_UP = auto()
    MOVE_LEFT = auto()
    MOVE_RIGHT = auto()
    MOVE_DOWN = auto()
    RESTART = auto()


@dataclass(frozen=True)
class InputCommand:
    """The movement and restart request resolved from input intents."""

    movement: Movement = (0.0, 0.0)
    restart: bool = False


def resolve_intents(intents: Iterable[InputIntent]) -> InputCommand:
    """Combine directional intents and report whether restart was requested."""
    dx = 0.0
    dy = 0.0
    restart = False

    for intent in intents:
        if intent is InputIntent.MOVE_UP:
            dy -= 1.0
        elif intent is InputIntent.MOVE_LEFT:
            dx -= 1.0
        elif intent is InputIntent.MOVE_RIGHT:
            dx += 1.0
        elif intent is InputIntent.MOVE_DOWN:
            dy += 1.0
        elif intent is InputIntent.RESTART:
            restart = True
        else:
            raise ValueError(f"Unsupported input intent: {intent!r}")

    return InputCommand(movement=(dx, dy), restart=restart)