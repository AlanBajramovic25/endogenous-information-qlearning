import pandas as pd

df = pd.read_csv("results/monitoring_experiments.csv")

summary = df.groupby(
    ["monitoring_1", "monitoring_2"]
)[["profit_1", "profit_2"]].agg(["mean", "std", "count"])

print("\n--- Profit Variability by Monitoring structure ---")

print(summary.round(2))