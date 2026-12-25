import pandas as pd 
import numpy as np

df = pd.read_csv("results/monitoring_experiments.csv")

# separate the four information structure 

no_monitoring = df[
    (df["monitoring_1"] == False) & 
    (df["monitoring_2"] == False)
].sort_values("seed")

both_monitoring = df[
    (df["monitoring_1"] == True) & 
    (df["monitoring_2"] == True)
].sort_values("seed")

only_firm_1 = df[
    (df["monitoring_1"] == True) & 
    (df["monitoring_2"] == False)
].sort_values("seed")

only_firm_2 = df[
    (df["monitoring_1"] == False) & 
    (df["monitoring_2"] == True)
].sort_values("seed")


# compare economically equivalent positions 

differences = {
    "Neither monitors" : no_monitoring["profit_1"].to_numpy() - no_monitoring["profit_2"].to_numpy(),
    
    "Both monitor" : both_monitoring["profit_1"].to_numpy() - both_monitoring["profit_2"].to_numpy(),

    "Monitoring firms" : only_firm_1["profit_1"].to_numpy() - only_firm_2["profit_2"].to_numpy(),

    "Non-monitoring firms" : only_firm_1["profit_2"].to_numpy() - only_firm_2["profit_1"]
}


print("--- Symmetry check ---")

for name, values in differences.items() : 
    mean = np.mean(values)
    std = np.std(values, ddof = 1)
    se = std / np.sqrt(len(values))

    lower = mean - 1.96 * se
    upper = mean + 1.96 * se 

    print(f"\n{name}")
    print(f"Mean difference : {mean:.2f}")
    print(f"Approx. 95% CI : [{lower:.2f}, {upper:.2f}]")
