prices = [7, 1, 5, 3, 6, 4]
minimum_price = prices[0]
maximum_profit = 0
for i in prices:
    if i < minimum_price:
        minimum_price = i 
    profit = i - maximum_profit
    if profit > maximum_profit:
        maximum_profit = profit 
print("Maximum profit:", maximum_profit)
