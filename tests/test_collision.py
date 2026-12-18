import config

from core.entities import Coin, Lane, Player, Vehicle
from core.logic import Game, check_collision, collect_coins
from main import create_game, update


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


def test_collect_coin_removes_it_and_adds_points():
    player = Player(x=100, y=100)
    coin = Coin(x=100, y=100, value=5)
    lane = Lane(y=100, obstacles=[coin])

    assert collect_coins(player, [lane]) == 5
    assert lane.obstacles == []


def test_game_collects_coin_only_once():
    player = Player(x=100, y=100)
    coin = Coin(x=100, y=100, value=5)
    lane = Lane(y=100, obstacles=[coin])
    game = Game(player=player, lanes=[lane])

    game.update(0)
    assert game.player.score == 5

    game.update(0)
    assert game.player.score == 5


def test_main_update_handles_coins_in_lane_obstacles():
    game = create_game()

    update(0, game, (0.0, 0.0))

    assert any(isinstance(obstacle, Coin) for lane in game.lanes for obstacle in lane.obstacles)
