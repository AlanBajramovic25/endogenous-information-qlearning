import numpy as np
import pandas as pd

from equilibrium import compute_payoffs

#load final experiment data 
df = pd.read_csv("results/final_experiments.csv")

#calculate estimated payoffs 

R, S, T, P = compute_payoffs(df)

print("---Final Estimated payoffs---")
print(f"R = {R:.2f}")
print(f"S = {S:.2f}")
print(f"T = {T:.2f}")
print(f"P = {P:.2f}")

print("\n----Monitoring cost thresholds---")
print(f"P - S = {P-S:.2f}")
print(f"T - R = {T-R:.2f}")

#bootstrap uncertainty 

rng = np.random.default_rng(42)

seeds = df["seed"].unique()

threshold_1 = []
threshold_2 = []

for i in range(2000) : 
    sampled_seeds = rng.choice(
        seeds, size=len(seeds), replace = True
    )

    sample = pd.concat([
        df[df["seed"] == seed]
        for seed in sampled_seeds
    ], ignore_index=True)

    R_b, S_b, T_b, P_b = compute_payoffs(sample)

    threshold_1.append(P_b - S_b)
    threshold_2.append(T_b - R_b)

print("\n---Bootstrap 95% intervals ---- ")

for name, values in [
    ("P - S", threshold_1),
    ("T - R", threshold_2)
]: 
    lower, upper = np.percentile(values, [2.5, 97.5])
    print(f"{name} : [{lower:.2f}, {upper:.2f}] ")


#test whether monitoring incentives are strategic substitutes 

difference = np.array(threshold_2) - np.array(threshold_1)

lower, upper = np.percentile(difference, [2.5, 97.5])

print("\n----STrategic substitutability test---")
print(f"Estimated difference: {(T-R)-(P-S):.2f}")
print(f"95% bootstrap interval : [{lower:.2f}, {upper:.2f}]")