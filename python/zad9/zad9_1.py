import random
import pygame

# obejście problemu z cyklicznym importem fontów z pygame, inaczej crashuje
from pygame import (
    _freetype as freetype,
)

WIDTH = 800
HEIGHT = 600
FPS = 60
START_FALL_SPEED = 75.0
SPEED_INCREASE_PER_SECOND = 1.5
MAX_FALL_SPEED = 200.0
START_SPAWN_INTERVAL = 0.9
SPAWN_INTERVAL_DECREASE_PER_SECOND = 0.01
MIN_SPAWN_INTERVAL = 0.3

BACKGROUND = (16, 36, 58)
SNOW_COLOR = (234, 247, 255)
TEXT_COLOR = (255, 255, 255)


class Snowflake(pygame.sprite.Sprite):
    def __init__(self, speed: float) -> None:
        super().__init__()
        self.radius = random.randint(9, 15)
        size = self.radius * 2  # żeby nie ucięło koła w kwadrat
        self.image = pygame.Surface((size, size), pygame.SRCALPHA)
        center = (size // 2, size // 2)
        pygame.draw.circle(self.image, SNOW_COLOR, center, self.radius)

        self.rect = self.image.get_rect()
        self.rect.centerx = random.randint(self.radius, WIDTH - self.radius)
        self.y = float(-self.radius)
        self.rect.centery = round(self.y)
        self.speed = speed

    def update(self, dt: float) -> None:
        self.y += self.speed * dt
        self.rect.centery = round(self.y)


class Game:
    def __init__(self) -> None:
        pygame.init()
        # pygame.font importuje się błędnie w zainstalowanym buildzie pod Pythonem 3.14
        freetype.init()
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        pygame.display.set_caption("Padający śnieg")
        self.clock = pygame.time.Clock()
        self.font = freetype.Font(None, 30)
        self.large_font = freetype.Font(None, 56)
        self.small_font = freetype.Font(None, 23)
        self.create_items()

    def create_items(self) -> None:
        self.snowflakes = pygame.sprite.Group()
        self.score = 0
        self.game_over = False
        self.game_time = 0.0
        self.spawn_timer = 0.0

    def handle_events(self) -> bool:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False

            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                if self.game_over:
                    self.create_items()
                else:
                    self.melt_snowflake(event.pos)

            if event.type == pygame.KEYDOWN and event.key == pygame.K_r:
                if self.game_over:
                    self.create_items()

        return True

    def melt_snowflake(self, position: tuple[int, int]) -> None:
        # Sprawdź najpierw płatki narysowane najwyżej, jeśli nachodzą na siebie.
        for flake in reversed(self.snowflakes.sprites()):
            dx = position[0] - flake.rect.centerx
            dy = position[1] - flake.rect.centery
            if dx * dx + dy * dy <= flake.radius * flake.radius:
                flake.kill()
                self.score += 1
                break

    def update(self, dt: float) -> None:
        if self.game_over:
            return

        self.game_time += dt
        self.spawn_timer += dt
        spawn_interval = max(
            MIN_SPAWN_INTERVAL,
            START_SPAWN_INTERVAL - self.game_time * SPAWN_INTERVAL_DECREASE_PER_SECOND,
        )
        if self.spawn_timer >= spawn_interval:
            self.spawn_timer -= spawn_interval
            speed = min(
                START_FALL_SPEED + self.game_time * SPEED_INCREASE_PER_SECOND,
                MAX_FALL_SPEED,
            )
            self.snowflakes.add(Snowflake(speed))

        self.snowflakes.update(dt)
        for flake in self.snowflakes:
            if flake.rect.bottom >= HEIGHT:
                self.game_over = True
                break

    def draw(self) -> None:
        self.screen.fill(BACKGROUND)
        self.snowflakes.draw(self.screen)

        score_text = self.render_text(
            self.font, f"Stopione płatki: {self.score}", TEXT_COLOR
        )
        self.screen.blit(score_text, (16, 16))

        if self.game_over:
            overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
            overlay.fill(color=(6, 19, 33, 190))
            self.screen.blit(overlay, (0, 0))

            title = self.render_text(self.large_font, "Koniec gry!", TEXT_COLOR)
            score = self.render_text(
                self.font, f"Stopione płatki: {self.score}", (213, 232, 245)
            )
            restart = self.render_text(
                self.small_font,
                "Kliknij, aby zagrać ponownie (R)",
                (159, 200, 229),
            )
            self.screen.blit(
                title, title.get_rect(center=(WIDTH // 2, HEIGHT // 2 - 45))
            )
            self.screen.blit(
                score, score.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 5))
            )
            self.screen.blit(
                restart, restart.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 45))
            )

        pygame.display.flip()

    def render_text(
        self, font: freetype.Font, text: str, color: tuple[int, int, int]
    ) -> pygame.Surface:
        # pygame._freetype.Font.render zwraca parę (Surface, Rect).
        rendered_surface, _ = font.render(text, color)
        return rendered_surface

    def play(self) -> None:
        running = True
        while running:
            dt = self.clock.tick(FPS) / 1000.0
            running = self.handle_events()
            self.update(dt)
            self.draw()

        pygame.quit()


if __name__ == "__main__":
    game = Game()
    game.play()
