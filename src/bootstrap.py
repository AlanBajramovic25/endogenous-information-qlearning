import numpy as np 
import pandas as pd 

from equilibrium import compute_payoffs

df = pd.read_csv("results/monitoring_experiments.csv")

rng = np.random.default_rng(42)

seeds = df["seed"].unique()
n_boostrap = 1000

threshold_1 = []
threshold_2 = []

for i in range(n_boostrap) : 
    sampled_seeds = rng.choice(seeds, size = len(seeds), replace = True)

    # Resample complete simulation seeds 
    sample = pd.concat([
        df[df["seed"] == seed]
        for seed in sampled_seeds
    ], ignore_index = True)

    R, S, T, P = compute_payoffs(sample)

    threshold_1.append(P - S)
    threshold_2.append(T - R)

print("\n --- Boostrap Results ---") 

for name, values in [
    ("P - S", threshold_1), 
    ("T - R", threshold_2)
] : 
    lower, upper = np.percentile(values, [2.5, 97.5])
    print(f"\n{name}")
    print(f"Mean : {np.mean(values):.2f}")
    print(f"95% boostrap interval : [{lower:.2f}, {upper:.2f}]")