import numpy as np
from collections import defaultdict
from game import SnakeGameAI, BLOCK_SIZE, LEFT, RIGHT, UP, DOWN

class Agent:
    def __init__(self):
        self.epsilon = 1.0
        self.epsilon_min = 0.01
        self.epsilon_decay = 0.995
        self.gamma = 0.9
        self.lr = 0.1
        self.n_games = 0
        self.q_table = defaultdict(lambda: np.zeros(3))

    def get_state(self, game: SnakeGameAI):
        head_x, head_y = game.head

        point_l = (head_x - BLOCK_SIZE, head_y)
        point_r = (head_x + BLOCK_SIZE, head_y)
        point_u = (head_x, head_y - BLOCK_SIZE)
        point_d = (head_x, head_y + BLOCK_SIZE)

        dir_l = game.direction == LEFT
        dir_r = game.direction == RIGHT
        dir_u = game.direction == UP
        dir_d = game.direction == DOWN

        danger_straight = (
            (dir_r and game.is_collision(point_r)) or
            (dir_l and game.is_collision(point_l)) or
            (dir_u and game.is_collision(point_u)) or
            (dir_d and game.is_collision(point_d))
        )
        danger_right = (
            (dir_u and game.is_collision(point_r)) or
            (dir_d and game.is_collision(point_l)) or
            (dir_l and game.is_collision(point_u)) or
            (dir_r and game.is_collision(point_d))
        )
        danger_left = (
            (dir_d and game.is_collision(point_r)) or
            (dir_u and game.is_collision(point_l)) or
            (dir_r and game.is_collision(point_u)) or
            (dir_l and game.is_collision(point_d))
        )

        food_x, food_y = game.food

        food_left  = food_x < head_x
        food_right = food_x > head_x
        food_up    = food_y < head_y
        food_down  = food_y > head_y

        state = (
            int(danger_straight),
            int(danger_right),
            int(danger_left),
            int(dir_l),
            int(dir_r),
            int(dir_u),
            int(dir_d),
            int(food_left),
            int(food_right),
            int(food_up),
            int(food_down),
        )
        return state

    def select_action(self, state):
        if np.random.rand() < self.epsilon:
            move = np.random.randint(0, 3)
        else:
            qs = self.q_table[state]
            move = np.argmax(qs)

        action = np.zeros(3)
        action[move] = 1
        return action, move

    def learn(self, state, action_idx, reward, next_state, done):
        current_q = self.q_table[state][action_idx]
        max_future_q = 0 if done else np.max(self.q_table[next_state])

        new_q = current_q + self.lr * (reward + self.gamma * max_future_q - current_q)
        self.q_table[state][action_idx] = new_q

        if done:
            self.n_games += 1
            if self.epsilon > self.epsilon_min:
                self.epsilon *= self.epsilon_decay
