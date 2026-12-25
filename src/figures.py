import pandas as pd 
import matplotlib.pyplot as plt 

df = pd.read_csv("results/final_experiments.csv")

#average prices across both firms 
df["average_price"] = (df["price_1"] + df["price_2"]) /2

summary = df.groupby(["monitoring_1", "monitoring_2"])["average_price"].mean()

labels = ["(0,0)", "(0,1)", "(1,0)", "(1,1)"]
plt.figure(figsize=(8,5))
plt.bar(labels, summary.values)
plt.axhline(20, color = "black", linestyle = "--", label = "Competitive Price")
plt.axhline(60, color="red", linestyle="--", label="Monopoly Price")

plt.xlabel("Monitoring Structure")
plt.ylabel("Average price")
plt.title("Algorithmic pricing and monitoring")

plt.legend()

plt.tight_layout()

plt.savefig("results/monitoring_prices.png", dpi = 300)

plt.close()

print("Figure saved : results/monitoring_prices.png")

#average joint profit across monitoring structures 

df["total_profit"] = df["profit_1"] + df["profit_2"]

profit_summary = df.groupby(["monitoring_1", "monitoring_2"])["total_profit"].mean()

plt.figure(figsize= (8,5))

plt.bar(labels, profit_summary.values)

plt.xlabel("Monitoring structure")
plt.ylabel("Average joint profit")
plt.title("Joint profits and information acquisition")

plt.tight_layout()
plt.savefig("results/monitoring_profits.png", dpi = 300)

plt.close()

print("Figure saved : results/monitoring_profits.png")

#estimated monitoring equilibria by information cost 

threshold_1 = 85.07
threshold_2 = 213.19
fig, ax = plt.subplots(figsize=(10,3))
ax.axvspan(0, threshold_1, alpha = 0.3, label = "both firms monitor")
ax.axvspan(threshold_1, threshold_2, alpha = 0.3, label = "asymmetric monitoring")
ax.axvspan(threshold_2, 300, alpha = 0.3, label = "neither firm monitors")

ax.axvline(threshold_1, linestyle="--", color="black")
ax.axvline(threshold_2, linestyle="--", color="black")

ax.set_xlim(0,300)
ax.set_yticks([])
ax.set_xlabel("monitoring cost (k)")
ax.set_title("estimated Nash Equilibrium regions")

ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.25), ncol=3)
plt.tight_layout()
plt.savefig("results/equilibrium_regions.png", dpi=300, bbox_inches="tight")

plt.close()

print("Figure saved : results/equilibrium_regions.png")