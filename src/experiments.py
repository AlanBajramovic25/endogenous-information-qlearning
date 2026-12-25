import numpy as np
import pandas as pd

from simulation import run_simulation, evaluate_agents

def compare_monitoring(n_periods=50000, n_runs=20) : 
    configurations = [
        (False, False),
        (False, True),
        (True, False),
        (True, True)
    ]

    results = []

    for monitoring_1, monitoring_2 in configurations : 
        for seed in range(n_runs) : 

            # Train both agents 

            _, _, _, _, firm_1, firm_2 = run_simulation(
                n_periods = n_periods,
                monitoring_1=monitoring_1,
                monitoring_2=monitoring_2,
                seed = seed
            )

            #Evaluate learned strategies 

            p1, p2, profit1, profit2 = evaluate_agents(
                firm_1, firm_2,
                monitoring_1 = monitoring_1,
                monitoring_2=monitoring_2,
                n_periods=1000
                )

            results.append({
                "monitoring_1":monitoring_1, 
                "monitoring_2":monitoring_2,
                "seed":seed, 
                "price_1":np.mean(p1),
                "price_2":np.mean(p2),
                "profit_1":np.mean(profit1),
                "profit_2":np.mean(profit2)
            })

    return pd.DataFrame(results)

if __name__ == "__main__" : 

    df = compare_monitoring(
        n_periods=200000,
        n_runs=20
    )

    df.to_csv("results/final_experiments.csv", index=False)
    
    print("\n ---Average results by information structure---")

    summary = df.groupby(
        ["monitoring_1", "monitoring_2"]
    )[["price_1", "price_2", "profit_1", "profit_2"]].agg(["mean", "std"])

    print(summary.round(2))



