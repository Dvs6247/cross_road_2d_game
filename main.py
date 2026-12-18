import pygame
import config
from core.entities import Coin, Lane, Vehicle
from core.logic import Game
from view.assets import get_font
from view.renderer import draw


def create_game() -> Game:
    """Create the player and a visible set of alternating traffic lanes."""
    lanes = []
    for lane_index in range(config.ROAD_LANE_COUNT):
        direction = 1 if lane_index % 2 == 0 else -1
        lane_y = (config.SAFE_ZONE_ROWS + lane_index) * config.GRID_SIZE
        lane = Lane(
            y=lane_y,
            kind="road",
            direction=direction,
            speed=config.VEHICLE_MIN_SPEED + (lane_index % 3) * 35,
        )
        vehicle_y = lane_y + (config.GRID_SIZE - config.VEHICLE_HEIGHT) // 2
        for vehicle_index in range(2):
            vehicle_x = 100 + vehicle_index * 400
            if direction < 0:
                vehicle_x = config.SCREEN_WIDTH - vehicle_x - config.VEHICLE_WIDTH
            lane.obstacles.append(
                Vehicle(
                    x=vehicle_x,
                    y=vehicle_y,
                    speed=lane.speed,
                    direction=direction,
                    color=config.COLOR_VEHICLES[
                        (lane_index + vehicle_index) % len(config.COLOR_VEHICLES)
                    ],
                )
            )

        coin_x = 200 + lane_index * 80
        if coin_x + config.COIN_SIZE > config.SCREEN_WIDTH:
            coin_x -= config.SCREEN_WIDTH
        coin_y = lane_y + (config.GRID_SIZE - config.COIN_SIZE) // 2
        lane.obstacles.append(Coin(x=coin_x, y=coin_y))
        lanes.append(lane)
    return Game(lanes=lanes)


def update(dt: float, game: Game, movement: tuple[float, float]) -> None:
    """Advance the game and recycle traffic that leaves the screen."""
    game.update(dt, movement)
    for lane in game.lanes:
        for vehicle in lane.obstacles:
            if not isinstance(vehicle, Vehicle):
                continue
            if vehicle.direction > 0 and vehicle.x > config.SCREEN_WIDTH:
                vehicle.x = -vehicle.width
            elif vehicle.direction < 0 and vehicle.x + vehicle.width < 0:
                vehicle.x = config.SCREEN_WIDTH


def movement_from_keys(keys: pygame.key.ScancodeWrapper) -> tuple[float, float]:
    """Translate held arrow/WASD keys into a movement vector."""
    return (
        float(keys[pygame.K_RIGHT] or keys[pygame.K_d])
        - float(keys[pygame.K_LEFT] or keys[pygame.K_a]),
        float(keys[pygame.K_DOWN] or keys[pygame.K_s])
        - float(keys[pygame.K_UP] or keys[pygame.K_w]),
    )


def main():
    pygame.init()
    screen = pygame.display.set_mode((config.SCREEN_WIDTH, config.SCREEN_HEIGHT))
    pygame.display.set_caption("Crossy Road 2D")
    clock = pygame.time.Clock()
    font = get_font(22, bold=True)
    game = create_game()
    accumulator = 0.0
    running = True

    try:
        while running:
            frame_time = min(
                clock.tick(config.RENDER_FPS) / 1000,
                config.MAX_FRAME_TIME,
            )
            accumulator += frame_time

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                elif event.type == pygame.KEYDOWN and event.key == pygame.K_r:
                    game = create_game()

            while accumulator >= config.FIXED_TIMESTEP:
                keys = pygame.key.get_pressed()
                update(
                    config.FIXED_TIMESTEP,
                    game,
                    movement_from_keys(keys) if not game.game_over else (0.0, 0.0),
                )
                accumulator -= config.FIXED_TIMESTEP

            draw(screen, game, font)
            pygame.display.flip()
    finally:
        pygame.quit()


if __name__ == "__main__":
    main()