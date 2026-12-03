print('''4. Shopping Bill Generator
Question: Write a Python program to generate a shopping bill for five products. Accept the product
names, quantities and prices from the user. Calculate the individual product costs and display the final
bill amount.
Concepts to Use:
• Variables
• Strings and numeric data types
• input() function
• Type conversion
• Arithmetic operators
• Multiplication and addition
• Output formatting''')
print()

print("Welcome to Electronic Store Billing")

product1_name = input("Enter the Product1 Model Name: ")
product1_quantity = int(input("Enter Your Quantity: "))
product1_price = int(input("Enter the Price: "))

product2_name = input("Enter the Product2 Model Name: ")
product2_quantity = int(input("Enter Your Quantity: "))
product2_price = int(input("Enter the Price: "))

product3_name = input("Enter the Product3 Model Name: ")
product3_quantity = int(input("Enter Your Quantity: "))
product3_price = int(input("Enter the Price: "))

product4_name = input("Enter the Product4 Model Name: ")
product4_quantity = int(input("Enter Your Quantity: "))
product4_price = int(input("Enter the Price: "))

product5_name = input("Enter the Product5 Model Name: ")
product5_quantity = int(input("Enter Your Quantity: "))
product5_price = int(input("Enter the Price: "))

print(f'''Your Bills Contains the Following
1. Product1 Name: {product1_name} Cost: {product1_price} Quantity: {product1_quantity} = {product1_price*product1_quantity}
2. Product2 Name: {product2_name} Cost: {product2_price} Quantity: {product2_quantity} = {product2_price*product2_quantity}
3. Product3 Name: {product3_name} Cost: {product3_price} Quantity: {product3_quantity} = {product3_price*product3_quantity}
4. Product4 Name: {product4_name} Cost: {product4_price} Quantity: {product4_quantity} = {product4_price*product4_quantity}
5. Product5 Name: {product5_name} Cost: {product5_price} Quantity: {product5_quantity} = {product5_price*product5_quantity}

Your Total Bill is :  = {product1_price*product1_quantity + product2_price*product2_quantity + product3_price*product3_quantity + product4_price*product4_quantity + product5_price*product5_quantity}
''')
print("--------------------------------------------------------------------------------")
print()

print("AI Suggested.")
print("Welcome to Electronic Store Billing")

product1_name = input("Enter Product 1 Model Name: ")
product1_quantity = int(input("Enter Quantity: "))
product1_price = float(input("Enter Price: "))

product2_name = input("Enter Product 2 Model Name: ")
product2_quantity = int(input("Enter Quantity: "))
product2_price = float(input("Enter Price: "))

product3_name = input("Enter Product 3 Model Name: ")
product3_quantity = int(input("Enter Quantity: "))
product3_price = float(input("Enter Price: "))

product4_name = input("Enter Product 4 Model Name: ")
product4_quantity = int(input("Enter Quantity: "))
product4_price = float(input("Enter Price: "))

product5_name = input("Enter Product 5 Model Name: ")
product5_quantity = int(input("Enter Quantity: "))
product5_price = float(input("Enter Price: "))

total1 = product1_quantity * product1_price
total2 = product2_quantity * product2_price
total3 = product3_quantity * product3_price
total4 = product4_quantity * product4_price
total5 = product5_quantity * product5_price

grand_total = total1 + total2 + total3 + total4 + total5

print("\n========== SHOPPING BILL ==========")

print(f"1. {product1_name} | {product1_quantity} x {product1_price:.2f} = {total1:.2f}")
print(f"2. {product2_name} | {product2_quantity} x {product2_price:.2f} = {total2:.2f}")
print(f"3. {product3_name} | {product3_quantity} x {product3_price:.2f} = {total3:.2f}")
print(f"4. {product4_name} | {product4_quantity} x {product4_price:.2f} = {total4:.2f}")
print(f"5. {product5_name} | {product5_quantity} x {product5_price:.2f} = {total5:.2f}")

print("-----------------------------------")
print(f"Grand Total: Rs. {grand_total:.2f}")
print("===================================")