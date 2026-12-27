#Endogenous information acquisition and Qlearning in Bertrand competition 

**Author:** Alan Bajramovic  
**Student ID:** 21809058  
**University:** HEC Lausanne — University of Lausanne  
**Course:** Advanced Data Analysis 2026  
**Academic Year:** 2026–2027

**Research Report:** [View PDF](report/ADA_Alan_Bajramovic.pdf)

## overview 

this project investigates how endogenous information acquisition affects algorithmic pricing in repeated Bertrand competition. 

two firms compete by setting prices using independent tabular Qlearning agents. before competition, each firm can choose whether to acquire information about its competitor's previous price. 

the project studies how monitoring affects prices, profits, and firms' inentives to acquire information

## model 

the market consists of 2 firms selling a homogeneous product

- demand : Q(p) = max(0, 100-p)
- marginal cost : 20
- price grid : 20, 24, ..., 60
- algorithm : independant tabular Qlearning

without monitoring, an agent observes its own previous price. 

with moniroting, it observes both its own previous price and its competitor's previous price

the monitoring decision is analyzed using a 2 stage game, where the 1st stage payoffs are estimated from repeated pricing simulations. 

## experimental setup 
the final experiment uses : 

- 200'000 training periods
- 1'000 evaluation periods without learning
- 20 random seeds per information structure
- 4 monitoring structures : (0,0), (0,1), (1,0), (1,1)
- learning rate : 0.1
- discount factor : 0.9
- epsilon-greedy exploration decreasing from 0.20 to 0.01

monitoring costs are introduced in the 1st stage information acquisition game

## installation 

install dependencies : 
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## reproducing the results 

run all commands from the project root
generate simulation results 

```bash
python src/experiments.py
```

analyze estimated payoffs and bootstrap intervals : 

```bash
python src/final_analysis.py
```

generate the main figures : 

```bash
python src/figures.py
```

## main findings 

the final experiments suggest that the private inventive to acquire monitoring depends on whether the competing firm already monitors. 

the estimated monitoring thresholds are : 

- P - S = 85.07
- T - R = 213.19

the estimated incentives are strategically substitutable : the gain from acquiring monitoring is larger when the rival does not already monitor.

these findiings depend on the chose simulation protocol and do not establish general convergence of multi agent Qlearning 

## project structure 
- 'src/' : simulation, analysis and validation scripts
- 'results/' experimental datasets and generated figures 
- 'requirements.txt' : python dependencies

## AI assistance 
This project was developed with the assistance of artificial intelligence tools. In particular,
an AI-based language model (ChatGPT by OpenAI) was used as a support tool during the
development process.
The AI was used to help clarify technical concepts, debug code, structure the project archi-
tecture and improve the clarity and organization of the written report.
All design decisions, model choices, implementation, experiments, and interpretations of
results were made by the author.
The use of AI assistance did not replace independent reasoning or understanding, but served
as a complementary aid, similar to consulting documentation or online technical ressources.