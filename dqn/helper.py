import matplotlib.pyplot as plt
from IPython.display import clear_output

plt.ion()

def plot(scores, mean_scores):
    clear_output(wait=True)
    plt.figure()
    plt.title('Training Progress')
    plt.xlabel('Number of Games')
    plt.ylabel('Score')
    plt.plot(scores)
    plt.plot(mean_scores)
    plt.show()
    plt.pause(0.001)
