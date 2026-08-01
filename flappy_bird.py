import pygame
import random
import sys
pygame.init()

WIDTH, HEIGHT = 400, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Flappy Bird")
clock = pygame.time.Clock()
FPS = 60

# Colors
SKY_BLUE = (78, 192, 202)
GROUND_BROWN = (222, 184, 135)
GROUND_DARK = (160, 130, 98)
BIRD_YELLOW = (255, 213, 79)
BIRD_ORANGE = (255, 152, 0)
PIPE_GREEN = (76, 175, 80)
PIPE_DARK_GREEN = (56, 142, 60)
WHITE = (255, 255, 255)
BLACK = (30, 30, 30)

# Fonts
font_big = pygame.font.SysFont("arial", 48, bold=True)
font_med = pygame.font.SysFont("arial", 28, bold=True)
font_small = pygame.font.SysFont("arial", 20)


# Game constants
GRAVITY = 0.5
FLAP_STRENGTH = -8.5
PIPE_SPEED = 3
PIPE_GAP = 160
PIPE_FREQUENCY_MS = 1400
GROUND_HEIGHT = 80
BIRD_RADIUS = 16



# Bird class
class Bird:
    def __init__(self):
        self.x = WIDTH // 3
        self.y = HEIGHT // 2
        self.velocity = 0
        self.radius = BIRD_RADIUS
        self.angle = 0

    def flap(self):
        self.velocity = FLAP_STRENGTH

    def update(self):
        self.velocity += GRAVITY
        self.y += self.velocity
        # tilt bird based on velocity (visual flair)
        self.angle = max(-25, min(90, self.velocity * 4))

    def get_rect(self):
        return pygame.Rect(
            self.x - self.radius, self.y - self.radius,
            self.radius * 2, self.radius * 2
        )

    def draw(self, surface):
        # Draw a simple rotated bird (body + wing + eye + beak)
        bird_surf = pygame.Surface((self.radius * 2 + 10, self.radius * 2 + 10), pygame.SRCALPHA)
        cx, cy = bird_surf.get_width() // 2, bird_surf.get_height() // 2

        # Body
        pygame.draw.circle(bird_surf, BIRD_YELLOW, (cx, cy), self.radius)
        # Wing
        pygame.draw.ellipse(bird_surf, BIRD_ORANGE, (cx - 12, cy - 2, 16, 10))
        # Eye
        pygame.draw.circle(bird_surf, WHITE, (cx + 6, cy - 6), 5)
        pygame.draw.circle(bird_surf, BLACK, (cx + 8, cy - 6), 2)
        # Beak
        pygame.draw.polygon(
            bird_surf, (255, 87, 34),
            [(cx + self.radius - 4, cy), (cx + self.radius + 8, cy - 3), (cx + self.radius + 8, cy + 3)]
        )

        rotated = pygame.transform.rotate(bird_surf, -self.angle)
        rect = rotated.get_rect(center=(self.x, self.y))
        surface.blit(rotated, rect)



# Pipe class

class Pipe:
    def __init__(self, x):
        self.x = x
        self.width = 60
        self.gap_y = random.randint(150, HEIGHT - GROUND_HEIGHT - 150)
        self.passed = False

    def update(self):
        self.x -= PIPE_SPEED

    def top_rect(self):
        return pygame.Rect(self.x, 0, self.width, self.gap_y - PIPE_GAP // 2)

    def bottom_rect(self):
        top_of_bottom = self.gap_y + PIPE_GAP // 2
        return pygame.Rect(self.x, top_of_bottom, self.width, HEIGHT - top_of_bottom - GROUND_HEIGHT)

    def draw(self, surface):
        top_rect = self.top_rect()
        bottom_rect = self.bottom_rect()

        # Top pipe
        pygame.draw.rect(surface, PIPE_GREEN, top_rect)
        pygame.draw.rect(surface, PIPE_DARK_GREEN, top_rect, 4)
        cap_h = 24
        pygame.draw.rect(surface, PIPE_GREEN,
                          (self.x - 5, top_rect.height - cap_h, self.width + 10, cap_h))
        pygame.draw.rect(surface, PIPE_DARK_GREEN,
                          (self.x - 5, top_rect.height - cap_h, self.width + 10, cap_h), 3)

        # Bottom pipe
        pygame.draw.rect(surface, PIPE_GREEN, bottom_rect)
        pygame.draw.rect(surface, PIPE_DARK_GREEN, bottom_rect, 4)
        pygame.draw.rect(surface, PIPE_GREEN,
                          (self.x - 5, bottom_rect.y, self.width + 10, cap_h))
        pygame.draw.rect(surface, PIPE_DARK_GREEN,
                          (self.x - 5, bottom_rect.y, self.width + 10, cap_h), 3)

    def off_screen(self):
        return self.x + self.width < 0



# Helper drawing functions

def draw_ground(surface, offset):
    ground_rect = pygame.Rect(0, HEIGHT - GROUND_HEIGHT, WIDTH, GROUND_HEIGHT)
    pygame.draw.rect(surface, GROUND_BROWN, ground_rect)
    # Simple scrolling stripe pattern
    stripe_w = 40
    for i in range(-1, WIDTH // stripe_w + 2):
        x = (i * stripe_w) - (offset % stripe_w)
        pygame.draw.line(surface, GROUND_DARK, (x, HEIGHT - GROUND_HEIGHT), (x, HEIGHT), 4)
    pygame.draw.rect(surface, GROUND_DARK, (0, HEIGHT - GROUND_HEIGHT, WIDTH, 6))


def draw_clouds(surface, clouds):
    for cx, cy, r in clouds:
        pygame.draw.circle(surface, WHITE, (int(cx), int(cy)), r)
        pygame.draw.circle(surface, WHITE, (int(cx) + r, int(cy) + 5), int(r * 0.8))
        pygame.draw.circle(surface, WHITE, (int(cx) - r, int(cy) + 5), int(r * 0.8))


def draw_text_center(surface, text, font, color, y, outline_color=None):
    text_surf = font.render(text, True, color)
    rect = text_surf.get_rect(center=(WIDTH // 2, y))
    if outline_color:
        for dx, dy in [(-2, 0), (2, 0), (0, -2), (0, 2)]:
            outline = font.render(text, True, outline_color)
            surface.blit(outline, outline.get_rect(center=(WIDTH // 2 + dx, y + dy)))
    surface.blit(text_surf, rect)


# Main game loop

def main():
    bird = Bird()
    pipes = []
    score = 0
    high_score = 0
    ground_offset = 0
    last_pipe_time = pygame.time.get_ticks()

    clouds = [
        [random.randint(0, WIDTH), random.randint(40, 200), random.randint(15, 25)]
        for _ in range(4)
    ]

    game_state = "start"  # start -> playing -> game_over

    running = True
    while running:
        dt = clock.tick(FPS)

        # ---------------- Event handling ----------------
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
                if event.key in (pygame.K_SPACE, pygame.K_UP):
                    if game_state == "start":
                        game_state = "playing"
                        bird.flap()
                    elif game_state == "playing":
                        bird.flap()
                    elif game_state == "game_over":
                        pass
                if event.key == pygame.K_r and game_state == "game_over":
                    bird = Bird()
                    pipes = []
                    score = 0
                    last_pipe_time = pygame.time.get_ticks()
                    game_state = "start"

            if event.type == pygame.MOUSEBUTTONDOWN:
                if game_state == "start":
                    game_state = "playing"
                    bird.flap()
                elif game_state == "playing":
                    bird.flap()

        # ---------------- Update ----------------
        ground_offset += PIPE_SPEED

        for c in clouds:
            c[0] -= 0.5
            if c[0] < -30:
                c[0] = WIDTH + 30
                c[1] = random.randint(40, 200)

        if game_state == "playing":
            bird.update()

            now = pygame.time.get_ticks()
            if now - last_pipe_time > PIPE_FREQUENCY_MS:
                pipes.append(Pipe(WIDTH + 20))
                last_pipe_time = now

            for pipe in pipes:
                pipe.update()

            pipes = [p for p in pipes if not p.off_screen()]

            # Scoring
            for pipe in pipes:
                if not pipe.passed and pipe.x + pipe.width < bird.x:
                    pipe.passed = True
                    score += 1

            # Collisions
            bird_rect = bird.get_rect()
            if bird.y + bird.radius >= HEIGHT - GROUND_HEIGHT or bird.y - bird.radius <= 0:
                game_state = "game_over"
                high_score = max(high_score, score)

            for pipe in pipes:
                if bird_rect.colliderect(pipe.top_rect()) or bird_rect.colliderect(pipe.bottom_rect()):
                    game_state = "game_over"
                    high_score = max(high_score, score)

        elif game_state == "start":
            # gentle float
            bird.y = HEIGHT // 2 + int(6 * pygame.math.Vector2(1, 0).rotate(pygame.time.get_ticks() * 0.1).x)

        # ---------------- Draw ----------------
        screen.fill(SKY_BLUE)
        draw_clouds(screen, clouds)

        for pipe in pipes:
            pipe.draw(screen)

        draw_ground(screen, ground_offset)
        bird.draw(screen)

        # Score
        if game_state == "playing":
            draw_text_center(screen, str(score), font_big, WHITE, 60, outline_color=BLACK)

        if game_state == "start":
            draw_text_center(screen, "FLAPPY BIRD", font_big, WHITE, 150, outline_color=BLACK)
            draw_text_center(screen, "Press SPACE or CLICK to start", font_small, WHITE, 220, outline_color=BLACK)

        if game_state == "game_over":
            draw_text_center(screen, "GAME OVER", font_big, WHITE, 180, outline_color=BLACK)
            draw_text_center(screen, f"Score: {score}", font_med, WHITE, 240, outline_color=BLACK)
            draw_text_center(screen, f"Best: {high_score}", font_med, WHITE, 275, outline_color=BLACK)
            draw_text_center(screen, "Press R to restart", font_small, WHITE, 320, outline_color=BLACK)

        pygame.display.flip()

    pygame.quit()
    sys.exit()


if __name__ == "__main__":
    main()
