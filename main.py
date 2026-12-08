import pygame
import config


def update(dt):
    """Advance the game state by one fixed timestep."""


def draw(screen):
    screen.fill(config.COLOR_GRASS)


def main():
    pygame.init()
    screen = pygame.display.set_mode((config.SCREEN_WIDTH, config.SCREEN_HEIGHT))
    pygame.display.set_caption("Crossy Road 2D")
    clock = pygame.time.Clock()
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

            while accumulator >= config.FIXED_TIMESTEP:
                update(config.FIXED_TIMESTEP)
                accumulator -= config.FIXED_TIMESTEP

            draw(screen)
            pygame.display.flip()
    finally:
        pygame.quit()


if __name__ == "__main__":
    main()