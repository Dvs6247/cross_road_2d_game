import config

from core.entities import Lane, Player, Vehicle
from core.logic import Game, check_collision


def create_collision_game():
    """Create a player and a stationary vehicle overlapping the player."""
    player = Player(x=100, y=100)
    vehicle = Vehicle(x=100, y=100, speed=0)
    lane = Lane(y=100, obstacles=[vehicle])
    return Game(player=player, lanes=[lane]), vehicle


def reset_after_hit(game):
    """Move the player clear of the vehicle so the next hit can be registered."""
    game.player.x = 0
    game.player.y = 0
    game.update(0)


def test_player_starts_with_three_health():
    game, _ = create_collision_game()

    assert game.player.health == 3


def test_player_loses_health_on_each_of_three_hits():
    game, _ = create_collision_game()

    game.update(0)
    assert game.player.health == 2
    assert game.game_over is False

    reset_after_hit(game)
    game.player.x = 100
    game.player.y = 100
    game.update(0)
    assert game.player.health == 1
    assert game.game_over is False

    reset_after_hit(game)
    game.player.x = 100
    game.player.y = 100
    game.update(0)
    assert game.player.health == 0
    assert game.game_over is True
    assert game.game_over_reason == "collision"


def test_near_miss_does_not_trigger_collision():
    player = Player(x=100, y=100)
    vehicle = Vehicle(x=100 + config.GRID_SIZE, y=100, speed=0)
    lane = Lane(y=100, obstacles=[vehicle])

    assert check_collision(player, [lane]) is False

