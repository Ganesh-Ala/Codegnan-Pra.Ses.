# Day 14 – Independent Practice Session

**Date:** 09 December 2026 (Wednesday)  
**Practice Session:** PS-08  
**Related PFS Classroom Day:** Day 14  
**Batch:** PFS-HYD-072  
**Institute:** Codegnan, Hyderabad  
**Practice Mentor:** Hari Krishna Shetty

---

## 🎯 1. Practice Objective

Today's independent practice focused on Python assignment problems involving operators, conditional statements, membership operators and string operations.

The objective was to improve understanding of:

- Assignment operators
- Conditional statements
- Comparison and logical operators
- Membership operators
- Lists and strings
- String indexing and slicing
- String methods
- User input and output
- Problem-solving and debugging

---

## 🐍 2. Python Assignment Practice

### Task 3 – Assignment Operators Demonstration

**File:** `Day-02/Task3.py`

**Objective:** Initialize a variable with a value of 50 and demonstrate all assignment operators. Display the variable value after every operation.

**Operators practised:**

| Operator | Operation |
|---|---|
| `=` | Assignment |
| `+=` | Addition assignment |
| `-=` | Subtraction assignment |
| `*=` | Multiplication assignment |
| `/=` | Division assignment |
| `//=` | Floor division assignment |
| `%=` | Modulus assignment |
| `**=` | Exponentiation assignment |

**Concepts Practised:**

- Variables
- Assignment operators
- Updating variable values
- `print()` function

**Review Notes:**

- All eight assignment operators are demonstrated.
- The program follows the assignment requirements.
- Minor spelling corrections are required in output labels: `Intial` → `Initial` and `Expontiation` → `Exponentiation`.

---

### Task 4 – Student Scholarship Eligibility Checker

**File:** `Day-02/Task4.py`

**Objective:** Check whether a student is eligible for a scholarship based on the given conditions.

**Eligibility Conditions:**

- Student age must be between 18 and 25.
- Student percentage must be greater than or equal to 85.
- Family annual income must be less than ₹3,00,000.

**Concepts Practised:**

- Variables
- User input
- Type conversion
- Comparison operators
- Logical operators (`and`, `or`, `not`)
- Boolean expressions
- Conditional statements

**Review Notes:**

- The program checks all three eligibility conditions.
- The age and percentage conditions are correctly included.
- The income condition uses `< 300000`, as required.
- The combined condition correctly uses the logical `and` operator.

---

### Task 5 – Membership Operators: Search Program

**File:** `Day-02/Task5.py`

**Objective:** Accept five programming languages from the user, store them in a list, and search for a language entered by the user.

The assignment also requires demonstrating membership operators with strings.

**Concepts Practised:**

- Lists
- Strings
- User input
- List creation
- Membership operators (`in`, `not in`)
- String comparison

**Review Notes:**

- Five languages are collected from the user.
- The languages are stored in a list.
- The `in` operator correctly checks whether the searched language exists in the list.
- The separate string membership demonstration using `in` and `not in` still needs to be added.

---

### Task 1 – String Information Display

**File:** `Day-03/Task1.py`

**Objective:** Accept the user's full name, city and college name. Display each detail separately along with its string length.

**Concepts Practised:**

- String data type
- Variables
- `input()` function
- `print()` function
- `len()` function
- String concatenation

**Review Notes:**

- All three inputs are collected.
- The length of each entered string is displayed.
- Correct the variable spelling `collge_name` to `college_name`.

---

### Task 2 – String Indexing and Slicing

**File:** `Day-03/Task2.py`

**Objective:** Accept a word from the user and perform the following operations:

- Display the first character.
- Display the last character.
- Display the first three characters.
- Display the last three characters.
- Display the string in reverse order.

**Concepts Practised:**

- String indexing
- Positive indexing
- Negative indexing
- String slicing
- Step value in slicing
- String length using `len()`

**Review Notes:**

- First-character and last-character indexing are implemented.
- First-three-character slicing is implemented.
- Reverse slicing is implemented.
- The last-three-character expression currently displays the characters in reverse order. Use `word[-3:]` to display the last three characters in their original order.
- Consider handling empty input before accessing `word[0]` or `word[-1]`.

---

### Task 3 – String Operations

**File:** `Day-03/Task3.py`

**Objective:** Accept two strings and perform the following operations:

- Join both strings.
- Display both strings with a space between them.
- Repeat the first string five times.
- Display the combined string in uppercase and lowercase.

**Concepts Practised:**

- String concatenation (`+`)
- String repetition (`*`)
- `upper()` method
- `lower()` method
- Variables
- User input

**Review Notes:**

- String concatenation is implemented.
- String repetition is implemented, but the current program repeats the combined string instead of only the first string.
- The uppercase and lowercase output operations still need to be added.

---

### Task 4 – Name Formatting Application

**File:** `Day-03/Task4.py`

**Objective:** Accept a user's full name with unnecessary spaces and different letter cases. Clean the input and display:

- Name without leading and trailing spaces.
- Name in uppercase.
- Name in lowercase.
- Name in title case.
- Number of characters in the cleaned name.
- First name and last name separately.

**Concepts Practised:**

- `strip()` method
- `upper()` method
- `lower()` method
- `title()` method
- `split()` method
- `len()` function
- String indexing
- String slicing

**Review Notes:**

- The program accepts the full name.
- The current chained `and` expression does not perform all the requested formatting operations separately.
- The second chained string-method expression also ends with title case rather than displaying each required format.
- Implement each formatting operation separately.
- Add first-name and last-name extraction using `split()` and indexing.
- Calculate the length of the cleaned name.

---

## 📚 3. Concepts Practised

- Python variables
- Assignment operators
- User input and output
- Type conversion
- Comparison operators
- Logical operators
- Conditional statements
- Boolean expressions
- Lists
- Membership operators
- String concatenation
- String repetition
- Positive and negative indexing
- String slicing
- String methods
- String length calculation

---

## 📈 4. Practice Review

| Program | Review Status |
|---|---|
| Assignment Operators Demonstration | Implemented – Minor spelling corrections |
| Student Scholarship Eligibility Checker | Logic reviewed – Correct |
| Membership Operators Search Program | List search implemented – String demonstration pending |
| String Information Display | Implemented – Variable spelling correction |
| String Indexing and Slicing | Implemented – Last-three-character correction and empty-input handling |
| String Operations | Partially implemented – Uppercase, lowercase and first-string repetition pending |
| Name Formatting Application | Needs Correction – Formatting and name extraction logic |

**Note:** These statuses are based on source-code inspection. They do not independently confirm successful execution of every program.

---

## 🔍 5. Improvements to Work On

1. Correct spelling mistakes in variable names and output labels.
2. Demonstrate membership operators with both lists and strings.
3. Practise positive and negative string indexing.
4. Understand the difference between `word[-1:-4:-1]` and `word[-3:]`.
5. Practise string concatenation and repetition separately.
6. Use `upper()` and `lower()` to display the required results.
7. Understand how `strip()`, `split()` and `title()` work.
8. Avoid unnecessary chaining of string methods.
9. Test programs with different inputs, including empty strings.
10. Improve code readability and output formatting.

---

## 🎓 6. Learning Outcome

This practice session helped strengthen my understanding of Python assignment operators, scholarship eligibility conditions, membership operators, lists, string indexing, slicing and string methods.

I also identified areas requiring improvement in string operations, formatting logic and handling different input cases.

---

## 📌 7. Next Practice Goals

- Revise assignment operators.
- Practise membership operators with lists and strings.
- Improve understanding of string indexing and slicing.
- Complete the pending string operations.
- Correct the name formatting application.
- Test all programs with different inputs.
- Continue solving Python assignments independently.
- Maintain regular GitHub documentation.

---

**PS-08 Status:** Practice Files Recorded – Code Review Completed – Corrections Identified.

**Learning consistently. Practising independently. Improving every session.**