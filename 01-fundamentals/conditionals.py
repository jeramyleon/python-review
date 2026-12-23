# If statement 

age = 27 

if age >= 18:
    print("You are an adult")

# If-else statement 

age = 16 

if age >= 18:
    print("You are an adult")
else:
    print("You are a minor")

# If-elif-else statement

score = 85 

if score >= 90:
    print("Grade: A")
elif score >= 80:
    print("Grade: B")
elif score >= 70:
    print("Grade: C")
elif score >= 60:
    print("Grade: D")
else: 
    print("Grade: F")

# Independent if statements 

number = 10 

if number > 0:
    print("Positive")

if number % 2 == 0:
    print("Even")

if number >= 10:
    print("At least 10")

# Nested conditionals 

age = 27 
has_id = True 

if age >= 18:
    if has_id:
        print("Access granted")
    else:
        print("ID required")
else: 
    print("Access denied")

if age >= 18 and has_id:
    print("Access granted")
else:
    print("Access denied")

# Truthy and falsy conditions 

username = "Jeramy"

if username:
    print("Username exists")
else:
    print("Username is empty")

items = []

if not items:
    print("The list is empty")

# Conditional expression

age = 27 

status = "Adult" if age >= 18 else "Minor"

print(status)

number = 7 

result = "Even" if number % 2 == 0 else "Odd"

print(result) # Odd 

# Pass statement 

is_admin = True 

if is_admin:
    pass
else:
    print("Access denied")

# Match-case statement 

command = "start"

match command:
    case "start":
        print("Starting application")
    case "stop":
        print("Stopping application")
    case "restart":
        print("Restarting application")
    case _:
        print("Unknown command")

# Multiple matching patterns 

day = "Saturday"

match day:
    case "Saturday" | "Sunday":
        print("Weekend")
    case _:
        print("Weekday")

