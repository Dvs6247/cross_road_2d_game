import pytest
from game import Player, Car, Log, WaterTile, Coin, GRID_SIZE  # Adjust imports to match your project

@pytest.fixture
def player():
    """Creates a fresh player instance at a standard grid coordinate."""
    return Player(x=GRID_SIZE * 5, y=GRID_SIZE * 5)

def test_car_collision_triggers_game_over(player):
    """Player should die when overlapping with a moving car."""
    car = Car(x=player.x, y=player.y, speed=3)
    
    assert player.check_collision(car) is True
    player.handle_car_collision(car)
    assert player.is_alive is False

def test_near_miss_with_car(player):
    """Player should survive when a car is in an adjacent lane or space."""
    car_next_lane = Car(x=player.x, y=player.y - GRID_SIZE, speed=3)
    car_beside = Car(x=player.x + GRID_SIZE, y=player.y, speed=3)

    assert player.check_collision(car_next_lane) is False
    assert player.check_collision(car_beside) is False
    assert player.is_alive is True

# def test_water_hazard_without_log(player):
#     """Player should drown if landing on a water tile without a log underneath."""
#     water_tiles = [WaterTile(x=player.x, y=player.y)]
#     logs = []

    # player.check_environment(water_tiles=water_tiles, logs=logs)
    # assert player.is_alive is False

# def test_water_safe_when_on_log(player):
#     """Player should stay alive if standing on a log over a water tile."""
#     water_tiles = [WaterTile(x=player.x, y=player.y)]
#     logs = [Log(x=player.x, y=player.y, width=GRID_SIZE * 2, speed=2)]

    # player.check_environment(water_tiles=water_tiles, logs=logs)
    # assert player.is_alive is True
    # assert player.on_log is True

# def test_swept_off_screen_on_log(player):
#     """Player should lose if carried past the screen edge by a moving log."""
#     # Place player at the far right edge while riding a log moving right
#     player.x = GRID_SIZE * 10
#     screen_width = GRID_SIZE * 10
    
#     player.check_screen_bounds(screen_width=screen_width)
#     assert player.is_alive is False

def test_coin_pickup(player):
    """Player should collect a coin on contact, increasing score and removing the coin."""
    coin = Coin(x=player.x, y=player.y, value=1)
    coins = [coin]
    initial_score = player.score

    player.collect_coins(coins)
    assert player.score == initial_score + 1
    assert coin not in coins
