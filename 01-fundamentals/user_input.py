# Basic user input 

name = input("Enter your name: ")

print(f"Hello, {name}!")

# Input data types 

age = input("Enter your age: ")

print(age)
print(type(age)) # <class 'str'>

# Converting user input 

age = int(input("Enter your age: "))
price = float(input("Enter a price: "))

print(age)
print(type(age))

print(price)
print(type(price))

# Calculations with user input

num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

total = num1 + num2

print(f"Total: {total}")

# Cleaning user input 

username = input("Enter username: ").strip()
command = input("Enter command: ").strip().lower()

print(username)
print(command)

# Input with conditionals

age = int(input("Enter your age: "))

if age >= 18:
    print("Access denied")
else:
    print("Access denied")

# Input validation 

while True:
    answer = input("Continue? (yes/no): ").strip().lower()

    if answer in ("yes", "no"):
        break 
    
    print("Invalid input. Try again.")

print(f"You selected: {answer}")

# Handling invalid input 

while True:
    try: 
        age = int(input("Enter your age: "))

        if age < 0:
            print("Age cannot be negative.")
            continue 

        break
    except ValueError:
        print("Please enter a valid integer.")

print(f"Your age is {age}")

# Sentinel-controlled loop 

while True:
    command = input("Enter a command: ").strip().lower()

    if command == "quit":
        break

    print(f"Executing: {command}")

print("Program terminated")

