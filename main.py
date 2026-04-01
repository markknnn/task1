driver_name = input("Enter driver name: ")
destination = input("Enter destination: ")
distance = float(input("Enter distance (km): "))
consumption = float(input("Enter fuel consumption (L/100km): "))
fuel_price = float(input("Enter fuel price (KZT/L): "))


litres_needed = distance * consumption / 100
fuel_cost = litres_needed * fuel_price
cost_per_km = fuel_cost / distance


if distance < 100:
    category = "Short trip"
elif distance < 500:
    category = "Medium trip"
else:
    category = "Long trip"

print("=" * 30)
print("Driver :", driver_name)
print("Destination :", destination.upper())
print("Distance :", round(distance, 1), "km")
print("Fuel cost :", round(fuel_cost, 1), "KZT")
print("Category :", category)
print("=" * 30)

print("Cost breakdown:")
cost_per_km = fuel_cost / distance

for km in range(100, int(distance) + 1, 100):
    cost_so_far = cost_per_km * km
    print(km, "km →", round(cost_so_far, 1), "KZT")

print("Destination uppercase :", destination.upper())
print("Destination lowercase :", destination.lower())
print("Length :", len(destination))
print("Letter 'a' count :", destination.lower().count('a'))