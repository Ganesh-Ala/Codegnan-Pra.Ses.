print('''

5. Membership Operators – Search Program
Question: Create a Python program that accepts a list of five programming languages from the user. Ask
the user to enter a language to search for and display whether that language is available in the list.
Also demonstrate how membership operators work with strings.
Concepts to Use:
• Lists
• Strings
• User input
• Membership operators (in, not in)
• List creation
• String comparison
• print() function

''')
print()

languages = [
    input("Enter First Language: "),
    input("Enter Second Language: "),
    input("Enter Third Language: "),
    input("Enter Fourth Language: "),
    input("Enter Fifth Language: ")
    ]
search = input("Enter a Language to Search: ")

if search in languages:
    print("Yes")
else:
    print("No")