print('''
3. String Operations
Question: Accept two strings from the user and perform the following operations:
• Join both strings.
• Display both strings with a space between them.
• Repeat the first string five times.
• Display the combined string in uppercase and lowercase.
Concepts to Use:
• String concatenation (+)
• String repetition (*)
• upper() method
• lower() method
• Variables
• User input
''')
print()

str1 = input("Enter a Word: ")
str2 = input("Enter a Another Word: ")
join = str1 + " " + str2 + " "
print(join)
print(join * 5)
print(join.upper())
print(join.lower())