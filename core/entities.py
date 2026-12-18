"""Data models for the game's moving and static entities."""

from dataclasses import dataclass, field
from typing import List

import config


@dataclass
class Player:
    """The player character, positioned in pixel coordinates."""

    x: float = config.PLAYER_START_CELL[0] * config.GRID_SIZE
    y: float = config.PLAYER_START_CELL[1] * config.GRID_SIZE
    width: int = config.PLAYER_SIZE
    height: int = config.PLAYER_SIZE
    speed: float = config.PLAYER_SPEED
    color: tuple = config.COLOR_PLAYER
    score: int = 0
    health: int = 3


@dataclass
class Obstacle:
    """A collidable object positioned in pixel coordinates."""

    x: float = 0.0
    y: float = 0.0
    width: int = config.GRID_SIZE
    height: int = config.GRID_SIZE
    color: tuple = config.COLOR_ROAD_MARKING


@dataclass
class Vehicle(Obstacle):
    """A vehicle moving horizontally through a road lane."""

    width: int = config.VEHICLE_WIDTH
    height: int = config.VEHICLE_HEIGHT
    speed: float = config.VEHICLE_MIN_SPEED
    direction: int = 1
    color: tuple = config.COLOR_VEHICLES[0]


@dataclass
class Coin(Obstacle):
    """A collectible coin positioned in pixel coordinates."""

    width: int = config.COIN_SIZE
    height: int = config.COIN_SIZE
    color: tuple = config.COLOR_COIN
    value: int = config.COIN_VALUE


@dataclass
class Lane:
    """A horizontal strip of the world containing obstacles."""

    y: float = 0.0
    width: int = config.SCREEN_WIDTH
    height: int = config.GRID_SIZE
    kind: str = "road"
    direction: int = 1
    speed: float = 0.0
    obstacles: List[Obstacle] = field(default_factory=list)
    