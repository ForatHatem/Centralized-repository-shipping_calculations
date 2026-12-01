# Shipping Cost Calculator

## Input package weight and shipping rate
weight = float(input("Enter the package weight in kilograms: "))
rate = float(input("Enter the shipping rate per kilogram: "))

## Calculate shipping cost
shipping_cost = weight * rate

## Display the result
print(f"For a package weighing {weight} kg at a rate of {rate} USD/kg, the shipping cost is: {shipping_cost} USD")

