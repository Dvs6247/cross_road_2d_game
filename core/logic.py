"""Movement, collision, scoring, and game-state rules."""

import math
from typing import Iterable, Optional, Tuple

import config
from .entities import Coin, Lane, Player, Vehicle


Movement = Tuple[float, float]


def move_player(player: Player, dx: float, dy: float, dt: float) -> None:
    """Move the player by a direction vector and elapsed time, within the screen."""
    if not math.isfinite(dt) or dt < 0:
        raise ValueError("dt must be a finite, non-negative number")
    if not math.isfinite(dx) or not math.isfinite(dy):
        raise ValueError("movement values must be finite numbers")

    magnitude = math.hypot(dx, dy)
    if magnitude > 1:
        dx /= magnitude
        dy /= magnitude

    player.x = min(
        max(0.0, player.x + dx * player.speed * dt),
        max(0.0, config.SCREEN_WIDTH - player.width),
    )
    player.y = min(
        max(0.0, player.y + dy * player.speed * dt),
        max(0.0, config.SCREEN_HEIGHT - player.height),
    )


def collect_coins(player: Player, lanes: Iterable[Lane]) -> int:
    """Remove coins overlapping the player and return their total point value."""
    points = 0

    for lane in lanes:
        remaining_obstacles = []
        for obstacle in lane.obstacles:
            if isinstance(obstacle, Coin) and (
                player.x < obstacle.x + obstacle.width
                and player.x + player.width > obstacle.x
                and player.y < obstacle.y + obstacle.height
                and player.y + player.height > obstacle.y
            ):
                points += obstacle.value
            else:
                remaining_obstacles.append(obstacle)

        lane.obstacles[:] = remaining_obstacles

    return points


def check_collision(player: Player, lanes: Iterable[Lane]) -> bool:
    """Return whether the player overlaps any obstacle, with configured padding."""
    margin = max(0, config.COLLISION_MARGIN)
    player_left = player.x + margin
    player_top = player.y + margin
    player_right = player.x + player.width - margin
    player_bottom = player.y + player.height - margin

    for lane in lanes:
        for obstacle in lane.obstacles:
            if isinstance(obstacle, Coin):
                continue
            obstacle_left = obstacle.x + margin
            obstacle_top = obstacle.y + margin
            obstacle_right = obstacle.x + obstacle.width - margin
            obstacle_bottom = obstacle.y + obstacle.height - margin
            if (
                player_left < obstacle_right
                and player_right > obstacle_left
                and player_top < obstacle_bottom
                and player_bottom > obstacle_top
            ):
                return True
    return False


class Game:
    """Owns the mutable game state and advances it one timestep at a time."""

    def __init__(
        self,
        player: Optional[Player] = None,
        lanes: Optional[Iterable[Lane]] = None,
    ) -> None:
        self.player = player if player is not None else Player()
        self.lanes = list(lanes) if lanes is not None else []
        self.game_over = False
        self.game_over_reason: Optional[str] = None
        self._starting_row = self._player_row()
        self._furthest_row = self._starting_row
        self._collision_active = False

    def update(self, dt: float, movement: Movement = (0.0, 0.0)) -> None:
        """Advance vehicles, player movement, score, and collision state."""
        if self.game_over:
            return
        if len(movement) != 2:
            raise ValueError("movement must contain horizontal and vertical values")
        if not math.isfinite(dt) or dt < 0:
            raise ValueError("dt must be a finite, non-negative number")

        for lane in self.lanes:
            for obstacle in lane.obstacles:
                if isinstance(obstacle, Vehicle):
                    obstacle.x += obstacle.speed * obstacle.direction * dt

        move_player(self.player, movement[0], movement[1], dt)
        current_row = self._player_row()
        self._furthest_row = min(self._furthest_row, current_row)
        self.player.score = max(
            self.player.score,
            max(0, self._starting_row - self._furthest_row) * config.SCORE_PER_ROW,
        )
        self.player.score += collect_coins(self.player, self.lanes)

        if check_collision(self.player, self.lanes):
            if not self._collision_active:
                self.player.health = max(0, self.player.health - 1)
                self._collision_active = True

                if self.player.health <= 0:
                    self.game_over = True
                    self.game_over_reason = "collision"
        else:
            self._collision_active = False

    def _player_row(self) -> int:
        player_center_y = self.player.y + self.player.height / 2
        return int(player_center_y // config.GRID_SIZE)
    