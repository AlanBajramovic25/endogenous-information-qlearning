A = 100 
B = 1
MARGINAL_COST = 20

PRICE_GRID = [20, 24, 28, 32, 36, 40, 44, 48, 52, 56, 60]

def demand(price): 
    """Compute market demand at a given price"""
    return max(0, A-B*price)

def bertrand_profits(price_1, price_2): 
    """Compute profits for 2 firms in Bertrand competition"""

    if price_1 < price_2 : 
        profit_1 = (price_1 - MARGINAL_COST) * demand(price_1)
        profit_2 = 0 

    elif price_2 < price_1 : 
        profit_1 = 0
        profit_2 = (price_2 - MARGINAL_COST) * demand(price_2)

    else : 
        total_profit = (price_1 - MARGINAL_COST) * demand(price_1)

        profit_1 = total_profit / 2 
        profit_2 = total_profit / 2

    return profit_1, profit_2 

def nash_price() : 
    """Competitive Bertrand Benchmark"""
    return MARGINAL_COST 

def monopoly_price() : 
    """Joint-profit-maximizing price"""
    return (A + B * MARGINAL_COST) / (2 * B) 

def collusion_index(price) : 
    """ 
    Measure how far a price is from the competitive benchmark 
    0 = competitive price 
    1 = joint-profit-maximizing price 
    """
    p_nash = nash_price()
    p_monopoly = monopoly_price()

    return (price- p_nash) / (p_monopoly - p_nash) 









if __name__ == "__main__" : 
    test_prices = [
        (20,20),
        (40,40),
        (39,40),
        (60,60)
    ]
    for p1, p2 in test_prices : 
        profits = bertrand_profits(p1,p2)

    print(f"Prices are ({p1}, {p2}), and Profits are {profits}")
    print("\n--- Theoretical Benchmarks ---")
    print(f"NAsh price : {nash_price()}")
    print(f"Monopoly price : {monopoly_price()}") 
    print(f"Collusion index at p=40 : {collusion_index(40)}")

