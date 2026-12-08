import pygame


SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
FIXED_TIMESTEP = 1 / 60
MAX_FRAME_TIME = 0.25
RENDER_FPS = 60


def update(dt):
    """Advance the game state by one fixed timestep."""


def draw(screen):
    screen.fill((70, 170, 80))


def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption("Crossy Road 2D")
    clock = pygame.time.Clock()
    accumulator = 0.0
    running = True

    try:
        while running:
            frame_time = min(clock.tick(RENDER_FPS) / 1000, MAX_FRAME_TIME)
            accumulator += frame_time

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False

            while accumulator >= FIXED_TIMESTEP:
                update(FIXED_TIMESTEP)
                accumulator -= FIXED_TIMESTEP

            draw(screen)
            pygame.display.flip()
    finally:
        pygame.quit()


if __name__ == "__main__":
    main()