# Basic while loop

count = 0

while count < 5:
    print(count)
    count += 1

# Countdown

count = 5

while count > 0:
    print(count)
    count -= 1

print("Finished!")

# Infinite loop 

# while True:
#   print("Running forever")

# Missing increment 

# count = 0

# while count < 5:
#   print(count)

# Break statement 

count = 0

while True:
    if count == 5:
        break

    print(count)
    count += 1

# Continue statement 

count = 0

while count < 5:
    count += 1 

    if count == 3:
        continue 

    print(count)

# While-elese statement 

count = 0

while count < 3:
    print(count)
    count += 1
else:
    print("Loop completed")

count = 0

while count < 5:
    if count == 3:
        break 

    print(count)
    count += 1
else:
    print("Loop completed")

# Nested while loops 

i = 0

while i < 3:
    j = 0

    while j < 2:
        print(i, j)
        j += 1
    
    i += 1

# Accumulator pattern

number = 1
total = 0

while number <= 5:
    total += number
    number += 1

print(total) # 15 

# Flag-controlled loop 

running = True 
attempts = 0

while running:
    attempts += 1
    print(f"Attempt {attempts}")

    if attempts == 3:
        running = False 

print("Stopped")

# Retry pattern 

attempts = 0
max_attempts = 3 
success = False 

while attempts < max_attempts and not success:
    attempts += 1

    print(f"Attempt {attempts}")

    # Simulate a successful operation
    if attempts == 2:
        success = True
    
if success:
    print("Operation successful")
else:
    print("Maximum attempts reached")
