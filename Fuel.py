print("Petrol pump Billing")

name = input("Enter Customer name:")
fuel = input("Enter fuel type(petrol/Diesel):")
litre = float(input("Enter quantity in liters:"))
price = float(input("Enter price per litre:"))

total = price * litre 

print("\n Fuel bill")
print("Customers Name :", name)
print("Fuel type :",fuel )
print("Quantity :",litre )
print("Price per litre : ", price)
print("Total Fuel cost :",total)
