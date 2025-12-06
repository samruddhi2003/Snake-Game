import pygame
import random

# Game constants
BLOCK_SIZE = 20
SPEED = 60
WIDTH = 400
HEIGHT = 400

# Colors
WHITE = (255, 255, 255)
RED   = (200, 0, 0)
GREEN = (0, 200, 0)
BLACK = (0, 0, 0)

# Directions
RIGHT = 0
DOWN  = 1
LEFT  = 2
UP    = 3

class SnakeGameAI:
    def __init__(self, w=WIDTH, h=HEIGHT):
        pygame.init()
        self.w = w
        self.h = h
        self.display = pygame.display.set_mode((self.w, self.h))
        pygame.display.set_caption("AI Snake - Q-Learning")
        self.clock = pygame.time.Clock()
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
        self.frame_iteration = 0

    def _place_food(self):
        x = random.randint(0, (self.w - BLOCK_SIZE) // BLOCK_SIZE) * BLOCK_SIZE
        y = random.randint(0, (self.h - BLOCK_SIZE) // BLOCK_SIZE) * BLOCK_SIZE
        self.food = (x, y)
        if self.food in self.snake:
            self._place_food()

    def play_step(self, action):
        self.frame_iteration += 1

        # handle quit events
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                quit()

        # 1. move snake
        self._move(action)
        self.snake.insert(0, self.head)

        # 2. check collision
        reward = 0
        game_over = False
        if self.is_collision() or self.frame_iteration > 100 * len(self.snake):
            game_over = True
            reward = -10
            return reward, game_over, self.score

        # 3. check if food eaten
        if self.head == self.food:
            self.score += 1
            reward = 10
            self._place_food()
        else:
            self.snake.pop()

        # 4. update UI
        self._update_ui()
        self.clock.tick(SPEED)

        # 5. small penalty per step
        reward -= 0.1

        return reward, game_over, self.score

    def is_collision(self, pt=None):
        if pt is None:
            pt = self.head

        # hit boundary
        if pt[0] < 0 or pt[0] >= self.w or pt[1] < 0 or pt[1] >= self.h:
            return True

        # hit itself
        if pt in self.snake[1:]:
            return True

        return False

    def _update_ui(self):
        self.display.fill(BLACK)
        for x, y in self.snake:
            pygame.draw.rect(self.display, GREEN, pygame.Rect(x, y, BLOCK_SIZE, BLOCK_SIZE))
        pygame.draw.rect(self.display, RED, pygame.Rect(self.food[0], self.food[1], BLOCK_SIZE, BLOCK_SIZE))
        pygame.display.flip()

    def _move(self, action):
        # action: [1,0,0] -> straight, [0,1,0] -> right, [0,0,1] -> left
        counter_clockwise = [UP, LEFT, DOWN, RIGHT]
        clock_wise = [RIGHT, DOWN, LEFT, UP]

        idx = clock_wise.index(self.direction)

        if action[0] == 1:
            new_dir = clock_wise[idx]  # no change
        elif action[1] == 1:
            new_dir = clock_wise[(idx + 1) % 4]  # right turn
        else:
            new_dir = clock_wise[(idx - 1) % 4]  # left turn

        self.direction = new_dir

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
