import numpy as np
from simulation import run_simulation, evaluate_agents

#simulation A 

p1_a, p2_a, prof1_a, prof2_a, f1_a, f2_a = run_simulation(
    n_periods=5000, 
    monitoring_1= False, 
    monitoring_2= True, 
    seed=42
)

#simulation B : swap firm identities and random generators

p1_b, p2_b, prof1_b, prof2_b, f1_b, f2_b = run_simulation(
    n_periods=5000,
    monitoring_1=True,
    monitoring_2=False, 
    seed= 42,
    swap_rng= True
)

print("--- Firm identity swap test ---") 

print("Firm 1 A = Firm 2 B (prices) :", np.array_equal(p1_a, p2_b))

print("Firm 2 A = Firm 1 B (prices) :", np.array_equal(p2_a, p1_b))

print("Firm 1 A = Firm 2 B (profits) :", np.array_equal(prof1_a, prof2_b))

print("firm 2 A = Firm 1 B (profits) :", np.array_equal(prof2_a, prof1_b))

print("Q-tables exchanged correctly :", 
      np.array_equal(f1_a.q_table, f2_b.q_table)
      and np.array_equal(f2_a.q_table, f1_b.q_table))

#test evaluation without further learning 

ep1_a, ep2_a, er1_a, er2_a = evaluate_agents(f1_a, f2_a, False, True)

ep1_b, ep2_b, er1_b, er2_b = evaluate_agents(f1_b, f2_b, True, False)

print("Evaluation prices exchanged correctly :", 
      np.array_equal(ep1_a, ep2_b)
      and np.array_equal(ep2_a, ep1_b))

print("Evaluation profits exchanged correctly :", 
      np.array_equal(er1_a, er2_b)
      and np.array_equal(er2_a, er1_b))