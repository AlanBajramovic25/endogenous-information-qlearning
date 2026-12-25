import numpy as np 

class QLearningAgent : 

    def __init__(self, n_states, n_actions, alpha = 0.1, gamma = 0.9, epsilon = 0.1, rng = None) : 

        self.n_states = n_states
        self.n_actions = n_actions 
        self.alpha = alpha 
        self.gamma = gamma 
        self.epsilon = epsilon 

        self.rng = rng if rng is not None else np.random.default_rng()

        self.q_table = np.zeros((n_states, n_actions))

    def choose_action(self, state) : 
        """Select an action using an epsilon-greedy exploration"""

        if self.rng.random() < self.epsilon : 
            return int(self.rng.integers(self.n_actions))

        q_values = self.q_table[state]

        best_actions = np.flatnonzero(q_values == np.max(q_values))

        return int(self.rng.choice(best_actions)) 

    def update(self, state, action, reward, next_state) : 
        """Update the Q Table using the bellman equation""" 

        current_q = self.q_table[state, action]
        best_future_q = np.max(self.q_table[next_state]) 

        target = reward + self.gamma * best_future_q 

        self.q_table[state, action] += self.alpha * (target - current_q)

    def greedy_action(self, state) : 
        """Choose randomly among the best learned actions. """

        q_values = self.q_table[state]
        best_actions = np.flatnonzero(q_values == np.max(q_values))

        return int(self.rng.choice(best_actions))
    


if __name__ == "__main__" : 
    agent = QLearningAgent(n_states = 1, n_actions = 11)

    print("Initial Q-Table : ") 
    print(agent.q_table)

    agent.update(state = 0, action = 5, reward = 600, next_state = 0)

    print ("\n Updated Q-Table : ")
    print (agent.q_table)
