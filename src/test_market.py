from market import PRICE_GRID, bertrand_profits

print("--- Market Symmetry Test ---")

errors = 0

for price_1 in PRICE_GRID : 
    for price_2 in PRICE_GRID : 
        profit_1, profit_2 = bertrand_profits(price_1, price_2)

        reversed_profit_1, reversed_profit_2 = bertrand_profits(price_2, price_1)

        if (profit_1 != reversed_profit_2 or profit_2 != reversed_profit_1) : 

            errors += 1

            print("Symmetry error at : ", price_1, price_2)

print("\nNumber of symmetry errors : ", errors)