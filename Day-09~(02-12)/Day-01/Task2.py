print('''2. Student Marks Calculator
Question: Write a Python program to calculate the total marks and average marks of a student in five
subjects. Display the student name, individual subject marks, total marks and average marks.
Concepts to Use:
• Variables
• Integer and float data types
• input() function
• Type conversion using int() and float()
• Arithmetic operators
• print() function''')
print()

student = "Ganesh"
print(student)
subject1 = int(input("Enter Your Marks in Sub1: "))
subject2 = int(input("Enter Your Marks in Sub2: "))
subject3 = int(input("Enter Your Marks in Sub3: "))
subject4 = int(input("Enter Your Marks in Sub4: "))
subject5 = int(input("Enter Your Marks in Sub5: "))
print("Subject1 is: ", subject1)
print("Subject2 is: ", subject2)
print("Subject3 is: ", subject3)
print("Subject4 is: ", subject4)
print("Subject5 is: ", subject5)
total_marks = subject1 + subject2 + subject3 + subject4 + subject5
print(f"Your Total Marks are {total_marks}.")
print("Average is: ", total_marks / 5)
print("----------------------------------------------------------")