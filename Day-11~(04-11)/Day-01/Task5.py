print('''

5. Employee Salary Calculator 
Question: Write a Python program to collect employee ID, name, department and basic salary. Calculate 
HRA (20% of basic salary), DA (10% of basic salary) and gross salary. Display the complete employee 
salary details. 
Concepts to Use: 
• Variables 
• Integer, float and string data types 
• User input 
• Type conversion 
• Arithmetic operators 
• Percentage calculations 
• Output formatting 

''')
print()

print("Salary Calculator")
emp_id = int(input("Enter Your ID Number: "))
name = input("Enter Your Name: ")
department = input("Enter Your Department: ")
basic_salary = float(input("Enter Your Basic Salary: "))
hra = basic_salary * 20 / 100
da = 10 * basic_salary / 100
gross = basic_salary + hra + da
print(f'''
Your ID is: {emp_id}
Your Name is: {name}
Your Department is: {department}
Your Basic Salary is: {basic_salary}
Your HRA is: {hra}
Your DA is: {da}
Your Gross Salary is: {gross}
      ''')