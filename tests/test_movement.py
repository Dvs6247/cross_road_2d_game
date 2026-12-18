import pytest

import config
from core.entities import Player
from core.logic import move_player

@pytest.fixture
def player():
    """Create a player near the bottom-center of the screen."""
    start_x = (config.SCREEN_WIDTH // 2) // config.GRID_SIZE * config.GRID_SIZE
    start_y = config.SCREEN_HEIGHT - (config.GRID_SIZE * 2)
    return Player(x=start_x, y=start_y)

def test_initial_position(player):
    assert player.x % config.GRID_SIZE == 0
    assert player.y % config.GRID_SIZE == 0


def test_move_up(player):
    initial_y = player.y
    move_player(player, 0.0, -1.0, 1.0)
    assert player.y == pytest.approx(initial_y - player.speed)


def test_move_down(player):
    move_player(player, 0.0, 1.0, 1.0)
    assert player.y == config.SCREEN_HEIGHT - player.height


def test_move_left_and_right(player):
    initial_x = player.x
    move_player(player, -1.0, 0.0, 1.0)
    assert player.x == pytest.approx(initial_x - player.speed)

    move_player(player, 1.0, 0.0, 1.0)
    assert player.x == pytest.approx(initial_x)


def test_screen_boundaries(player):
    player.x = 0
    move_player(player, -1.0, 0.0, 1.0)
    assert player.x == 0

    player.x = config.SCREEN_WIDTH - player.width
    move_player(player, 1.0, 0.0, 1.0)
    assert player.x == config.SCREEN_WIDTH - player.width

    player.y = config.SCREEN_HEIGHT - player.height
    move_player(player, 0.0, 1.0, 1.0)
    assert player.y == config.SCREEN_HEIGHT - player.height
