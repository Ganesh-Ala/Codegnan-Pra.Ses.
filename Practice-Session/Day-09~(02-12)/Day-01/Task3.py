print('''3. Personal Profile Generator
Question: Write a Python program to collect personal details from a user and display them in a properly
formatted profile.
Concepts to Use:
• Variables
• String data type
• input() function
• String concatenation
• print() function
• Basic output formatting''')
print()

name = input("Enter Your Name: ")
age = input("Enter Your Age: ")
college = input("Enter Your College Name: ")
city = input("Enter Your College City: ")
stream = input("Enter Your Stream: ")
tech_lang = input("You are Comfortable in Which Programming Language: ")
print(f"My Name is {name} and I am {age} Years Old. Then My College Name is {college} which is Located at {city}. Then My Stream is {stream} and I am Comfortable with {tech_lang}.")
print("---------------------------------------------------------------------")
print()

print("AI Suggested")
name = input("Enter Your Name: ")
age = input("Enter Your Age: ")
college = input("Enter Your College Name: ")
city = input("Enter Your College City: ")
stream = input("Enter Your Stream: ")
tech_lang = input("You are Comfortable in Which Programming Language: ")

profile = "My Name is " + name + " and I am " + age + " Years Old."
profile = profile + " My College Name is " + college
profile = profile + " which is Located at " + city + "."
profile = profile + " My Stream is " + stream
profile = profile + " and I am Comfortable with " + tech_lang + "."

print(profile)