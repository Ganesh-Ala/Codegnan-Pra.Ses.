print('''
1. String Information Display
Question: Write a Python program to accept a user's full name, city and college name. Display all the
details separately. Also display the length of each string.
Concepts to Use:
• String data type
• Variables
• input() function
• print() function
• len() function
• String concatenation
''')
print()

full_name = input("Enter Your Full Name: ")
city = input("Enter Your City: ")
college_name = input("Enter Your College Name: ")

print(full_name, "length of Your Full Name is: ", len(full_name))
print(city, "length of Your City is: ", len(city))
print(college_name, "length of Your College Name is: ", len(college_name))