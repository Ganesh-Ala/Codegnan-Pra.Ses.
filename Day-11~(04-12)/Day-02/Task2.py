print('''

2. Number Comparison Program 
Question: Write a Python program to accept two numbers from the user and compare them. Display 
whether the first number is greater than, less than or equal to the second number. 
Concepts to Use: 
• Variables 
• User input 
• Type conversion 
• Comparison operators (==, !=, >, <, >=, <=) 
• Boolean values (True, False) 
• print() function 

''')
print()

num1 = int(input("Enter a Number: "))
num2 = int(input("Enter a Number: "))
if num1 > num2:
    print(num1, "is greater than", num2)
elif num2 > num1:
    print(num2, "is greater than", num1)
else:
    print("Both are Equal")

print()

print("Comparisons")
print("Equal to =", num1 == num2)
print("Not Equal =", num1 != num2)
print("Greater than =", num1 > num2)
print("Less than =", num1 < num2)
print("Greatthan or Equal =", num1 >= num2)
print("Lessthan or Equal =", num1 <= num2)