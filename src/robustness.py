import pandas as pd

from experiments import compare_monitoring
from equilibrium import compute_payoffs

training_periods = [20000, 50000, 100000]

results = []

for periods in training_periods : 
    print(f"\nTraining with {periods} periods...")

    df = compare_monitoring(n_periods=periods, n_runs=10)

    R, S, T, P = compute_payoffs(df)

    results.append({
        "training_periods": periods,
        "R": R,
        "S": S,
        "T": T,
        "P": P,
        "threshold_1": P-S,
        "threshold_2":T-R
    })

summary = pd.DataFrame(results)

print("\n--- Robustness Results ---")
print(summary.round(2).to_string(index=False))

summary.to_csv("results/robustness_training.csv", index=False)