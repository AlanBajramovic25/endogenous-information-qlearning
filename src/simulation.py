import numpy as np 
import matplotlib.pyplot as plt 

from market import PRICE_GRID, bertrand_profits
from agent import QLearningAgent
from information import get_state

def run_simulation(n_periods = 50000, monitoring_1 = False, monitoring_2 = False, seed = 42, swap_rng = False) : 

    if swap_rng : 
        rng_1 = np.random.default_rng(seed + 10000)
        rng_2 = np.random.default_rng(seed)

    else : 
        rng_1 = np.random.default_rng(seed)
        rng_2 = np.random.default_rng(seed + 10000)


    n_actions = len(PRICE_GRID)

    n_states_1 = n_actions ** 2 if monitoring_1 else n_actions
    n_states_2 = n_actions ** 2 if monitoring_2 else n_actions

    firm_1 = QLearningAgent(n_states_1, n_actions, rng = rng_1)
    firm_2 = QLearningAgent(n_states_2 , n_actions, rng = rng_2)

    # Initial actions before the first period 

    previous_action_1 = 0
    previous_action_2 = 0

    prices_1 = []
    prices_2 = []
    profits_1 = []
    profits_2 = [] 

    for t in range(n_periods) : 

        epsilon_start = 0.2
        epsilon_min = 0.01

        epsilon = max(epsilon_min, epsilon_start * (1-t / n_periods))

        firm_1.epsilon = epsilon 
        firm_2.epsilon = epsilon

        state_1 = get_state(previous_action_1, previous_action_2, monitoring_1, n_actions)
        state_2 = get_state(previous_action_2, previous_action_1, monitoring_2, n_actions)

        # Step 1 : firms choose their actions 
        action_1 = firm_1.choose_action(state_1)
        action_2 = firm_2.choose_action(state_2)

        # Step 2 : convert actions into prices 
        price_1 = PRICE_GRID[action_1]
        price_2 = PRICE_GRID[action_2] 

        # Step 3 : calculate profits 
        profit_1, profit_2 = bertrand_profits(price_1, price_2)

        # Step 4 : update the q-tables
        next_state_1 = get_state(action_1, action_2, monitoring_1, n_actions)
        next_state_2 = get_state(action_2, action_1, monitoring_2, n_actions)

        firm_1.update(state_1, action_1, profit_1, next_state_1)
        firm_2.update(state_2, action_2, profit_2, next_state_2)

        previous_action_1 = action_1
        previous_action_2 = action_2 

        # Step 5 : save the results 
        prices_1.append(price_1)
        prices_2.append(price_2)

        profits_1.append(profit_1)
        profits_2.append(profit_2)

    return prices_1, prices_2, profits_1, profits_2, firm_1, firm_2

def evaluate_agents(firm_1, firm_2, monitoring_1, monitoring_2, n_periods=1000):
    n_actions = len(PRICE_GRID)

    previous_action_1 = 0
    previous_action_2 = 0

    prices_1 = []
    prices_2 = []
    profits_1 = []
    profits_2 = []

    for t in range(n_periods) : 
        state_1 = get_state(previous_action_1, previous_action_2, monitoring_1, n_actions)
        state_2 = get_state(previous_action_2, previous_action_1, monitoring_2, n_actions)

        #Choose the best learned action without exploration
        action_1 = firm_1.greedy_action(state_1)
        action_2 = firm_2.greedy_action(state_2)

        price_1 = PRICE_GRID[action_1]
        price_2 = PRICE_GRID[action_2]

        profit_1, profit_2 = bertrand_profits(price_1, price_2)

        prices_1.append(price_1)
        prices_2.append(price_2)

        profits_1.append(profit_1)
        profits_2.append(profit_2)

        previous_action_1 = action_1 
        previous_action_2 = action_2 

    return prices_1, prices_2, profits_1, profits_2

if __name__ == "__main__" : 
    p1, p2, profit1, profit2, firm_1, firm_2 = run_simulation(n_periods=50000, monitoring_1= False, monitoring_2= True) 

    print("--- Simulation Results ---")

    print("Average price Firm 1 : ", np.mean(p1[-1000:]))
    print("Average price Firm 2 : ", np.mean(p2[-1000:]))

    print("Average profit Firm 1 : ", np.mean(profit1[-1000:]))
    print("Average profit Firm 2 : ", np.mean(profit2[-1000:]))

    print("\n --- Learned Strategies (state 0) ---")
    action_1 = np.argmax(firm_1.q_table[0])
    action_2 = np.argmax(firm_2.q_table[0])

    print("Preferred price Firm 1 in state 0 : ", PRICE_GRID[action_1])
    print("Preferred price Firm 2 in state 0 : ", PRICE_GRID[action_2])

    print("\n Q-values Firm 1 : ")
    print(np.round(firm_1.q_table[0], 2))

    print("\n Q-values Firm 2 : ")
    print(np.round(firm_2.q_table[0], 2))

    eval_p1, eval_p2, eval_profit1, eval_profit2 = evaluate_agents(firm_1, firm_2, monitoring_1= False, monitoring_2= True, n_periods= 1000)

    print("\n --- Evaluation Results ----")

    print("Average price firm 1 : ", np.mean(eval_p1))
    print("Average price firm 2 : ", np.mean(eval_p2))

    print("Average profit firm 1 : ", np.mean(eval_profit1))
    print("Average profit firm 2 : ", np.mean(eval_profit2))

    plt.figure(figsize = (10,5))

    plt.plot(p1[-500:], label = "Firm 1", alpha = 0.7)
    plt.plot(p2[-500:], label = "Firm 2", alpha = 0.7) 

    plt.axhline(20, color = "black", linestyle = "--", label = "competitive price") 

    plt.axhline(60, color = "red", linestyle = "--", label = "Monopoly price") 

    plt.xlabel("Period (last 500 observations)")
    plt.ylabel("Price")
    plt.title("Q-learning in repeated bertrand competition")

    plt.legend()
    plt.tight_layout()
    plt.savefig("results/price_evolution.png", dpi=150)
    plt.close()

    print("\n Graph saved in results/price_evolution.png")


def policy_stability(
        n_periods = 200000,
        monitoring_1 = True, 
        monitoring_2 = True,
        seed = 42
) : 
    rng_1 = np.random.default_rng(seed)
    rng_2 = np.random.default_rng(seed + 10000)

    n_actions = len(PRICE_GRID)

    n_states_1 = n_actions ** 2 if monitoring_1 else n_actions 
    n_states_2 = n_actions ** 2 if monitoring_2 else n_actions 

    firm_1 = QLearningAgent(n_states_1, n_actions, rng = rng_1)
    firm_2 = QLearningAgent(n_states_2, n_actions, rng = rng_2)

    previous_action_1 = 0
    previous_action_2 = 0 

    checkpoints = [50000, 100000, 150000, 200000]
    previous_policy_1 = None
    previous_policy_2 = None
    results = [] 

    for t in range(n_periods) : 
        epsilon = max(0.01, 0.2 * (1-t / n_periods))

        firm_1.epsilon = epsilon
        firm_2.epsilon = epsilon 

        state_1 = get_state(
            previous_action_1, previous_action_2, monitoring_1, n_actions
        )

        state_2 = get_state(
            previous_action_2, previous_action_1, monitoring_2, n_actions
        )

        action_1 = firm_1.choose_action(state_1)
        action_2 = firm_2.choose_action(state_2)

        profit_1, profit_2 = bertrand_profits(
            PRICE_GRID[action_1],
            PRICE_GRID[action_2]
        )

        next_state_1 = get_state(
            action_1, action_2, monitoring_1, n_actions
        )

        next_state_2 = get_state(
                    action_2, action_1, monitoring_2, n_actions
        )

        firm_1.update(state_1, action_1, profit_1, next_state_1)
        firm_2.update(state_2, action_2, profit_2, next_state_1)

        previous_action_1 = action_1
        previous_actions_2 = action_2 

        if t+1 in checkpoints : 
            policy_1 = np.argmax(firm_1.q_table, axis = 1)
            policy_2 = np.argmax(firm_2.q_table, axis=1)

            if previous_policy_1 is None : 
                change_1 = np.nan 
                change_2 = np.nan
            else : 
                change_1 = np.mean(policy_1 != previous_policy_1)
                change_2 = np.mean(policy_2 != previous_policy_2)

            results.append({
                "period" : t + 1, 
                "change_firm_1" : change_1,
                "change_firm_2" : change_2
            })

            previous_policy_1 = policy_1.copy()
            previous_policy_2 = policy_2.copy()
    
    return results 