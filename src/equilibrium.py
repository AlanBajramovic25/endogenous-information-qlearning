import pandas as pd

def compute_payoffs(df) : 

    # Average profits in symmetric configurations 

    no_monitoring = df[
        (df["monitoring_1"] == False ) & 
        (df["monitoring_2"] == False )
    ]

    both_monitoring = df[
            (df["monitoring_1"] == True ) & 
            (df["monitoring_2"] == True )
        ]

    R = no_monitoring[["profit_1", "profit_2"]].to_numpy().mean()
    P = both_monitoring[["profit_1", "profit_2"]].to_numpy().mean()

    # Average profits when only one firm monitors 

    only_firm_2 = df[
        (df["monitoring_1"] == False ) & 
        (df["monitoring_2"] == True )
    ]

    only_firm_1 = df[
        (df["monitoring_1"] == True ) & 
        (df["monitoring_2"] == False )
    ]

    S = (
        only_firm_2["profit_1"].mean() + only_firm_1["profit_2"].mean() 
    ) /2

    T = ( 
        only_firm_2["profit_2"].mean() + only_firm_1["profit_1"].mean() 
    ) /2

    return R, S, T, P


if __name__ == "__main__" : 

    df = pd.read_csv("results/monitoring_experiments.csv")

    R, S, T, P = compute_payoffs(df)

    print("--- Estimated payoffs ---")
    print(f"R = {R:.2f}")
    print(f"S = {S:.2f}")
    print(f"T = {T:.2f}")
    print(f"P = {P:.2f}")

    print("\n --- Monitoring cost thresholds ---")

    print(f"P - S = {P-S:.2f}")
    print(f"T - R = {T-R:.2f}")