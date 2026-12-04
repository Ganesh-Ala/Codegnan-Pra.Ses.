print('''

1. Mathematical Operations Calculator 
Question: Write a Python program to accept two numbers from the user and perform addition, 
subtraction, multiplication, division, floor division, modulus and exponentiation. Display all the results. 
Concepts to Use: 
• Variables 
• input() function 
• Type conversion using int() or float() 
• Arithmetic operators (+, -, *, /, //, %, **) 
• print() function 

''')
print()

print("Mathematical Operations Calculator")
num1 = int(input("Enter a Number: "))
num2 = int(input("Enter a Number: "))
addition = num1 + num2
subtraction = num1 - num2
multiplication = num1 * num2
division = num1 / num2
floor = num1 // num2
remainder = num1 % num2
exponentiation = num1 ** num2
print(f'''
      Added: {addition}, 
      Subtracted: {subtraction}, 
      Multiplied: {multiplication}, 
      Divided: {division}, 
      Floor Division: {floor}, 
      Modulus: {remainder}, 
      Exponent: {exponentiation}''')