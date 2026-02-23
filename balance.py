# Hard-coded price
price = 6700

# Assume customer pays 10000 shillings
payment = 10000

# Calculate change
change = payment - price

# Calculate number of each coin (largest to smallest)
coin1000 = change // 1000
remainder = change % 1000

coin500 = remainder // 500
remainder = remainder % 500

coin200 = remainder // 200
remainder = remainder % 200

coin100 = remainder // 100
remainder = remainder % 100

# Output
print("The price of your item is", price, "shillings, and your change is", change, "shillings.")
print("Here's the change that uses the fewest coins:\n")

print("1000 shillings:", coin1000)
print("500 shillings:", coin500)
print("200 shillings:", coin200)
print("100 shillings:", coin100)
