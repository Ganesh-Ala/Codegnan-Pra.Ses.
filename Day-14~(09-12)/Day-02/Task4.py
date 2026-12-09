print('''

4. Student Eligibility Checker
Question: Write a Python program to check whether a student is eligible for a scholarship.
Conditions:
• Student age must be between 18 and 25.
• Student percentage must be greater than or equal to 85.
• Family annual income must be less than ₹3,00,000.
Display whether the student is eligible or not.
Concepts to Use:
• Variables
• User input
• Type conversion
• Comparison operators
• Logical operators (and, or, not)
• Boolean expressions
• print() function

''')
print()

age = int(input("Enter Your Age: "))
percentage = float(input("Enter Your Percentage: "))
income = int(input("Enter Your Family Annual Income: "))
if age >= 18 and age <= 25 and percentage >= 85 and income < 300000:
    print("You are Eligible")
else:
    print("You are Not Eligible")