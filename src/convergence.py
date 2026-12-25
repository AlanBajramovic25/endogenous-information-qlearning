import numpy as np
import pandas as pd 
from market import PRICE_GRID

from simulation import run_simulation, evaluate_agents

training_periods= [50000, 100000, 200000]
seeds = [0, 1, 2, 3, 4]

results = []

for periods in training_periods : 
    print(f"Training {periods} periods ....")

    for seed in seeds : 
        *_, firm_1, firm_2 = run_simulation(
            n_periods = periods,
            monitoring_1 = True,
            monitoring_2 = True,
            seed = seed
        )

        p1, p2, profit1, profit2 = evaluate_agents(
            firm_1, firm_2,
            monitoring_1=True,
            monitoring_2=True,
            n_periods=1000
        )

        print(
            f"Seed {seed} : "
            f"Min price = {min(min(p1), min(p2))}, "
            f"Max price ={max(max(p1), max(p2))} "
        )

        assert max(p1) <= max(PRICE_GRID)
        assert max(p2) <= max(PRICE_GRID)

        results.append({
            "training_periods": periods, 
            "seed" : seed, 
            "price": (np.mean(p1) + np.mean(p2)) / 2, 
            "profit": (np.mean(profit1) + np.mean(profit2)) / 2
        })

df = pd.DataFrame(results)

print("\n --- Convergence diagnostic ---")

print(
    df.groupby("training_periods")[["price", "profit"]].agg(["mean", "std"]).round(2)
)

df.to_csv("results/convergence.csv", index = False)