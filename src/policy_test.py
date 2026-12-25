import pandas as pd 

from simulation import policy_stability

results = [] 

for seed in range(5) : 
    print(f"Testing seed {seed}...") 

    run_results = policy_stability(seed = seed)

    for row in run_results : 
        row["seed"] = seed 
        results.append(row) 

df = pd.DataFrame(results)

print("\n---Policy Stability Results---")

summary = df.groupby("period")[["change_firm_1", "change_firm_2"]].mean()

print((summary * 100).round(2))

df.to_csv("results/policy_stability.csv", index = False)