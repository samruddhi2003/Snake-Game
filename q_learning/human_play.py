import pygame
import random

# Constants
BLOCK_SIZE = 20
SPEED = 10       # slower for human play
WIDTH = 400
HEIGHT = 400

WHITE = (255, 255, 255)
RED   = (200, 0, 0)
GREEN = (0, 200, 0)
BLACK = (0, 0, 0)

RIGHT = 0
DOWN  = 1
LEFT  = 2
UP    = 3


class SnakeGameHuman:
    def __init__(self, w=WIDTH, h=HEIGHT):
        pygame.init()
        pygame.mixer.init()  # init sound system

        self.w = w
        self.h = h
        self.display = pygame.display.set_mode((self.w, self.h))
        pygame.display.set_caption("Snake - Human Play")
        self.clock = pygame.time.Clock()
        self.font = pygame.font.SysFont("arial", 20)
        self.big_font = pygame.font.SysFont("arial", 36)

        # Load sounds
        try:
            self.eat_sound = pygame.mixer.Sound("eat.wav")
        except Exception as e:
            print("Warning: could not load eat.wav:", e)
            self.eat_sound = None

        try:
            self.game_over_sound = pygame.mixer.Sound("game_over.wav")
        except Exception as e:
            print("Warning: could not load game_over.wav:", e)
            self.game_over_sound = None

        self.reset()

    def reset(self):
        self.direction = RIGHT
        self.head = (self.w // 2, self.h // 2)
        self.snake = [
            self.head,
            (self.head[0] - BLOCK_SIZE, self.head[1]),
            (self.head[0] - 2 * BLOCK_SIZE, self.head[1]),
        ]
        self.score = 0
        self.food = None
        self._place_food()

    def _place_food(self):
        x = random.randint(0, (self.w - BLOCK_SIZE) // BLOCK_SIZE) * BLOCK_SIZE
        y = random.randint(0, (self.h - BLOCK_SIZE) // BLOCK_SIZE) * BLOCK_SIZE
        self.food = (x, y)
        if self.food in self.snake:
            self._place_food()

    def is_collision(self, pt=None):
        if pt is None:
            pt = self.head

        if pt[0] < 0 or pt[0] >= self.w or pt[1] < 0 or pt[1] >= self.h:
            return True

        if pt in self.snake[1:]:
            return True

        return False

    def _update_ui(self):
        self.display.fill(BLACK)

        for x, y in self.snake:
            pygame.draw.rect(self.display, GREEN, pygame.Rect(x, y, BLOCK_SIZE, BLOCK_SIZE))
        pygame.draw.rect(self.display, RED, pygame.Rect(self.food[0], self.food[1], BLOCK_SIZE, BLOCK_SIZE))

        text = self.font.render(f"Score: {self.score}", True, WHITE)
        self.display.blit(text, [5, 5])

        pygame.display.flip()

    def _draw_game_over(self):
        self.display.fill(BLACK)
        text1 = self.big_font.render("GAME OVER", True, RED)
        text2 = self.font.render(f"Score: {self.score}", True, WHITE)
        text3 = self.font.render("Press R to restart, ESC to quit", True, WHITE)

        self.display.blit(text1, [self.w // 2 - text1.get_width() // 2, self.h // 2 - 60])
        self.display.blit(text2, [self.w // 2 - text2.get_width() // 2, self.h // 2 - 10])
        self.display.blit(text3, [self.w // 2 - text3.get_width() // 2, self.h // 2 + 30])

        pygame.display.flip()

    def _move(self):
        x, y = self.head
        if self.direction == RIGHT:
            x += BLOCK_SIZE
        elif self.direction == LEFT:
            x -= BLOCK_SIZE
        elif self.direction == DOWN:
            y += BLOCK_SIZE
        elif self.direction == UP:
            y -= BLOCK_SIZE
        self.head = (x, y)

    def run(self):
        running = True
        game_over = False

        while running:
            if not game_over:
                # Normal gameplay
                for event in pygame.event.get():
                    if event.type == pygame.QUIT:
                        running = False

                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_LEFT and self.direction != RIGHT:
                            self.direction = LEFT
                        elif event.key == pygame.K_RIGHT and self.direction != LEFT:
                            self.direction = RIGHT
                        elif event.key == pygame.K_UP and self.direction != DOWN:
                            self.direction = UP
                        elif event.key == pygame.K_DOWN and self.direction != UP:
                            self.direction = DOWN

                self._move()
                self.snake.insert(0, self.head)

                # Collision
                if self.is_collision():
                    print(f"Game Over! Final Score: {self.score}")
                    # Play game over sound
                    if self.game_over_sound:
                        self.game_over_sound.play()
                    game_over = True

                if not game_over:
                    # Food
                    if self.head == self.food:
                        self.score += 1
                        # Play eat sound
                        if self.eat_sound:
                            self.eat_sound.play()
                        self._place_food()
                    else:
                        self.snake.pop()

                    self._update_ui()
                    self.clock.tick(SPEED)
            else:
                # Game over screen: wait for restart / quit
                self._draw_game_over()
                for event in pygame.event.get():
                    if event.type == pygame.QUIT:
                        running = False
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_r:
                            self.reset()
                            game_over = False
                        elif event.key == pygame.K_ESCAPE:
                            running = False

        pygame.quit()


if __name__ == "__main__":
    game = SnakeGameHuman()
    game.run()
