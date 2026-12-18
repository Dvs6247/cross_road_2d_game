"""Draw the Crossy Road world and its user interface."""

import pygame

import config
from core.entities import Lane, Obstacle, Player
from core.logic import Game


SAFE_ZONE_COLOR = (82, 190, 92)
SAFE_ZONE_EDGE_COLOR = (55, 135, 67)
VEHICLE_WINDOW_COLOR = (185, 220, 230)


def draw_lane(
    screen: pygame.Surface,
    lane: Lane,
) -> None:
    """Draw a road strip and its dashed center markings."""
    lane_rect = pygame.Rect(0, int(lane.y), lane.width, lane.height)
    pygame.draw.rect(screen, config.COLOR_ROAD, lane_rect)

    marking_y = lane_rect.centery - 2
    for marking_x in range(0, lane.width, config.GRID_SIZE * 2):
        pygame.draw.rect(
            screen,
            config.COLOR_ROAD_MARKING,
            (marking_x + 8, marking_y, 24, 4),
        )


def draw_entity(
    screen: pygame.Surface,
    entity: Player | Obstacle,
) -> None:
    """Draw a player or vehicle using its world position and color."""
    rect = pygame.Rect(
        round(entity.x),
        round(entity.y),
        entity.width,
        entity.height,
    )
    pygame.draw.rect(screen, entity.color, rect, border_radius=5)

    if entity.width > entity.height:
        window = rect.inflate(-rect.width // 2, -rect.height // 3)
        pygame.draw.rect(screen, VEHICLE_WINDOW_COLOR, window, border_radius=3)


def draw_hud(
    screen: pygame.Surface,
    game: Game,
    font: pygame.font.Font,
) -> None:
    """Draw the score and concise controls/game-over status."""
    score = font.render(f"Score: {game.player.score}", True, config.COLOR_TEXT)
    screen.blit(score, (12, 10))

    health = font.render(f"Health: {game.player.health}", True, config.COLOR_TEXT)
    screen.blit(health, (12, 58))

    if game.game_over:
        message = font.render("Game over - press R to restart", True, config.COLOR_TEXT)
        message_rect = message.get_rect(
            center=(config.SCREEN_WIDTH // 2, config.SCREEN_HEIGHT // 2)
        )
        background = message_rect.inflate(32, 20)
        pygame.draw.rect(screen, (35, 35, 40), background, border_radius=8)
        screen.blit(message, message_rect)
    else:
        controls = font.render("Arrow keys / WASD to move", True, config.COLOR_TEXT)
        screen.blit(controls, (12, 34))


def draw(
    screen: pygame.Surface,
    game: Game,
    font: pygame.font.Font,
) -> None:
    """Draw the grassy banks, roads, traffic, player, and HUD."""
    screen.fill(SAFE_ZONE_COLOR)

    for lane in game.lanes:
        draw_lane(screen, lane)

    safe_zone_edges = (
        config.SAFE_ZONE_ROWS * config.GRID_SIZE,
        config.SCREEN_HEIGHT - config.SAFE_ZONE_ROWS * config.GRID_SIZE,
    )
    for edge_y in safe_zone_edges:
        pygame.draw.line(
            screen,
            SAFE_ZONE_EDGE_COLOR,
            (0, edge_y),
            (config.SCREEN_WIDTH, edge_y),
            3,
        )

    for lane in game.lanes:
        for obstacle in lane.obstacles:
            draw_entity(screen, obstacle)

    draw_entity(screen, game.player)
    draw_hud(screen, game, font)
