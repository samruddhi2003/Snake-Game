from game import SnakeGameAI
from agent import Agent

def train():
    game = SnakeGameAI()
    agent = Agent()

    while True:
        state_old = agent.get_state(game)
        action, action_idx = agent.select_action(state_old)

        reward, done, score = game.play_step(action)
        state_new = agent.get_state(game)

        agent.learn(state_old, action_idx, reward, state_new, done)

        if done:
            print(f"Game {agent.n_games}, Score: {score}, Epsilon: {agent.epsilon:.3f}")
            game.reset()

if __name__ == "__main__":
    train()
