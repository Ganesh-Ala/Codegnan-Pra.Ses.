print('''
4. Name Formatting Application
Question: Write a Python program to accept a user's full name with unnecessary spaces and different
letter cases. Clean the input and display:
• Name without leading and trailing spaces.
• Name in uppercase.
• Name in lowercase.
• Name in title case.
• Number of characters in the cleaned name.
• First name and last name separately.
Concepts to Use:
• strip() method
• upper() method
• lower() method
• title() method
• split() method
• len() function
• String indexing
• String slicing
''')
print()

name = input("Enter Your Full Name: ")
corrected = name.lstrip() and name.rstrip() and name.upper() and name.lower() and name.title()
print(corrected)
print(len(name))

corrected2 = name.lstrip().rstrip().upper().lower().title()
print(corrected2)