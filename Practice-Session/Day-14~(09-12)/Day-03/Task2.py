print('''
2. String Indexing and Slicing
Question: Write a Python program to accept a word from the user and perform the following
operations:
• Display the first character.
• Display the last character.
• Display the first three characters.
• Display the last three characters.
• Display the string in reverse order.
Concepts to Use:
• String indexing
• Positive indexing
• Negative indexing
• String slicing
• Step value in slicing
• String length using len()
''')
print()

word = input("Enter a Word: ")
print(word[0])
print(word[-1])
print(word[0:3])
print(word[-1:-4:-1])
print(word[::-1])