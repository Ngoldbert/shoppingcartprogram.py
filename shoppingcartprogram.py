foods = []
prices = []
total = 0

while True:
  food = input("Enter the food you want to purchase (q to quit): ")
  if food == "q":
    break
  else:
    price = float(input(f"Enter the price of {food}:RM "))
    prices.append(price)
    foods.append(food)

print("------YOUR CART------")

for food in foods:
  print(food)

for price in prices:
  total += price

print(f"Your total is: RM{total}")