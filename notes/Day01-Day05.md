AI Engineering Handbook
Volume 1 - Part A
Day 1 - Day 5
Chapter 1 - What Is Programming?
Definition
Programming is the process of giving instructions to a computer.

Example:

print("Hello")
Instruction:

Display Hello on the screen.
Why Does Programming Exist?
Computers cannot think.

Computers only execute instructions.

Programming allows humans to tell computers:

What to do
When to do it
How to do it
Real World Example
Calculator:

Human presses:
5 + 10

Program computes:
15
Without programming:

Computer is useless hardware.
Chapter 2 - Variables
Definition
A variable stores a value.

Example:

name = "Gowtham"
Here:

Variable Name:
name

Stored Value:
"Gowtham"
Why Do Variables Exist?
Without variables:

print("Gowtham")
print("25")
print("Guntur")
Information cannot be reused.

Variables allow storage.

Real World Analogy
Think of a labeled box.

Box Name:
name

Contents:
Gowtham
Example
name = "Gowtham"

print(name)
Output:

Gowtham
Key Insight
Variables let programs remember information.

Chapter 3 - Data Types
Why Data Types Exist
Different kinds of information need different representations.

Example:

Name
Age
Salary
True/False
cannot be stored identically.

STRING
Definition
Text data.

Example:

name = "Gowtham"
Uses
Names
Emails
Questions
AI prompts
INTEGER
Definition
Whole numbers.

Example:

age = 25
Uses
Counts
Scores
Quantities
FLOAT
Definition
Decimal numbers.

Example:

cgpa = 8.7
Uses
Percentages
Measurements
Calculations
BOOLEAN
Definition
True or False.

Example:

is_student = True
Uses
Decision making.

Example:

if is_student:
    print("Welcome")
Chapter 4 - Input and Output
Input
Input allows users to provide data.

Example:

name = input("Enter your name: ")
Output
Output displays information.

Example:

print(name)
Program Flow
Input
↓
Processing
↓
Output
This pattern exists in:

Websites
Mobile Apps
AI Systems
Games
Example
name = input("Name: ")

print("Hello", name)
AI Connection
User asks:

What is Verilog?
This is input.

AI generates answer.

Output is displayed.

Chapter 5 - Functions
Definition
A reusable block of code.

Example:

def greet():
    print("Hello")
Function Call
greet()
Output:

Hello
Why Functions Exist
Without functions:

Repeated code.

With functions:

Reusable code.

Real World Analogy
Remote control.

Button:

Power
Pressing button performs predefined action.

Function call works similarly.

Parameters
Definition
Inputs to a function.

Example:

def greet(name):
    print("Hello", name)
Call:

greet("Gowtham")
Output:

Hello Gowtham
Return Values
Definition
Function sends result back.

Example:

def add(a, b):
    return a + b
Usage:

answer = add(10, 20)

print(answer)
Output:

30
Why Return Exists
Without return:

Result disappears.

With return:

Result becomes reusable.

Chapter 6 - Conditions
Definition
Allow programs to make decisions.

Example:

age = 18

if age >= 18:
    print("Adult")
Why Conditions Exist
Programs must behave differently based on data.

Examples:

Login systems
Banking software
AI agents
Games
if
Example:

if score > 50:
    print("Passed")
if else
Example:

if score > 50:
    print("Passed")
else:
    print("Failed")
Real World Example
ATM:

Balance Available?
↓
Yes → Dispense Money
No  → Reject
Chapter 7 - Loops
Definition
Repeat code automatically.

Why Loops Exist
Without loops:

print("Hi")
print("Hi")
print("Hi")
Repeated manually.

With loops:

for i in range(3):
    print("Hi")
FOR LOOP
Use When
Number of repetitions known.

Example:

for i in range(5):
    print(i)
WHILE LOOP
Use When
Repeat until condition changes.

Example:

while True:
    print("Running")
Where It Appears Later
Chatbots.

Example:

while True:

    question = input()

    ...
Keep conversation alive.

Chapter 8 - Lists
Definition
Stores multiple values.

Example:

students = [
    "Gowtham",
    "Rahul",
    "Arjun"
]
Why Lists Exist
Instead of:

student1
student2
student3
Store everything together.

Access
students[0]
Output:

Gowtham
AI Connection
Conversation history later becomes:

messages = []
which is a list.

Chapter 9 - Dictionaries
Definition
Stores data using keys and values.

Example:

student = {
    "name": "Gowtham",
    "goal": "Build AI Agents"
}
Why Dictionaries Exist
Lists store:

Position
Dictionaries store:

Meaning
Access
student["name"]
Output:

Gowtham
Benefits
Organized
Readable
Scalable
AI Connection
Most AI applications use dictionaries.

Example:

{
    "role": "user",
    "content": "Hello"
}
Chapter 10 - JSON
Definition
JavaScript Object Notation.

A standard format for data exchange.

Example:

{
    "name": "Gowtham",
    "goal": "Build AI Agents"
}
Why JSON Exists
Different systems need a common language.

Example:

Python
↓
JSON
↓
Server
Problem Solved
Allows communication between:

Apps
APIs
Databases
AI Systems
Dictionary vs JSON
Python Dictionary:

student = {
    "name": "Gowtham"
}
JSON:

{
    "name": "Gowtham"
}
Mentally they look similar.

Key Insight
JSON is the language of APIs.

Later:

{
    "question": "What is Verilog?"
}
becomes an API request.

Day 1-5 Summary
You learned:

✅ Variables

✅ Data Types

✅ Input / Output

✅ Functions

✅ Parameters

✅ Return Values

✅ Conditions

✅ Loops

✅ Lists

✅ Dictionaries

✅ JSON

These are not isolated concepts.

They become the building blocks of:

Chatbots
AI Systems
Memory
APIs
Agents
End of Volume 1 - Part A
Next:

Volume 1 - Part B

Days 6-10

Topics:

APIs
Request/Response
Client/Server
OpenAI Ecosystem
API Keys
SDK
First AI App
Stateful Chatbots
Streamlit
Session State