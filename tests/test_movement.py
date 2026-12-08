import pytest
from game import Player, GRID_SIZE, SCREEN_WIDTH, SCREEN_HEIGHT  # Adjust imports to match your project

@pytest.fixture
def player():
    """Creates a fresh player instance near the bottom-center of the screen before each test."""
    start_x = (SCREEN_WIDTH // 2) // GRID_SIZE * GRID_SIZE
    start_y = SCREEN_HEIGHT - (GRID_SIZE * 2)
    return Player(x=start_x, y=start_y)

def test_initial_position(player):
    """Verify the player spawns on a valid grid coordinate."""
    assert player.x % GRID_SIZE == 0
    assert player.y % GRID_SIZE == 0

def test_move_up(player):
    """Moving up should decrease the Y coordinate by one grid unit."""
    initial_y = player.y
    player.move("UP")
    assert player.y == initial_y - GRID_SIZE

def test_move_down(player):
    """Moving down should increase the Y coordinate by one grid unit."""
    player.move("UP")  # Move up first so we aren't on the bottom edge
    initial_y = player.y
    player.move("DOWN")
    assert player.y == initial_y + GRID_SIZE

def test_move_left_and_right(player):
    """Horizontal movement should shift X by one grid unit."""
    initial_x = player.x
    player.move("LEFT")
    assert player.x == initial_x - GRID_SIZE

    player.move("RIGHT")
    assert player.x == initial_x

def test_screen_boundaries(player):
    """Player should not be able to hop outside the screen edges."""
    # Force player to the far left edge
    player.x = 0
    player.move("LEFT")
    assert player.x == 0

    # Force player to the far right edge
    player.x = SCREEN_WIDTH - GRID_SIZE
    player.move("RIGHT")
    assert player.x == SCREEN_WIDTH - GRID_SIZE

    # Force player to the bottom edge
    player.y = SCREEN_HEIGHT - GRID_SIZE
    player.move("DOWN")
    assert player.y == SCREEN_HEIGHT - GRID_SIZE

def test_blocked_by_obstacle(player):
    """Player should not move into a grid space occupied by a static obstacle (e.g., a tree or rock)."""
    obstacle_coords = [(player.x, player.y - GRID_SIZE)]
    initial_y = player.y

    # Assuming your move method accepts a list of obstacles or checks collision
    player.move("UP", obstacles=obstacle_coords)
    assert player.y == initial_y

def test_riding_moving_log(player):
    """Player should drift horizontally when standing on a moving river log."""
    log_speed = 2
    initial_x = player.x

    # Simulate one frame update while standing on a log
    player.update_on_log(log_speed)
    assert player.x == initial_x + log_speed
