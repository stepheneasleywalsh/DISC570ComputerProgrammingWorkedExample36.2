import matplotlib.pyplot as p
import random

p.ion() # Turn on interactive plots

# PRICES FOR THE FIRST 4 DAYS
prices = ([20000,20100,20500,19500])
p.title("Bitcoin price")
p.xlabel("Time (days)")
p.ylabel("Price of 1 Bitcoin in USD")
p.plot(prices)
p.draw()
p.pause(1)

# ADD IN MORE PRICES RANDOMLY
for day in range(10):
    newPrice = random.randint(18000,22000)
    prices.append(newPrice)
    p.clf()
    p.title("Bitcoin price")
    p.xlabel("Time (days)")
    p.ylabel("Price of 1 Bitcoin in USD")
    p.plot(prices)
    p.draw()
    p.pause(1)
