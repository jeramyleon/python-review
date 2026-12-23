# Iterating over a list 

fruits = ["apple", "banana", "orange"]

for fruit in fruits:
    print(fruit)

# range(stop)
for i in range(5):
    print(i) # 0, 1, 2, 3, 4

# range(start, stop)

for i in range(2, 6):
    print(i) # 2, 3, 4, 5

# range(start, stop, step)

for i in range(0, 10, 2):
    print(i) # 0, 2, 4, 6, 8

# Reverse iteration

for i in range(5, 0, -1):
    print(i) # 5, 4, 3, 2, 1

for fruit in reversed(fruits):
    print(fruit)

# Iterating over a string 

word = "Python"

for char in word:
    print(char)

# Enumerate 

fruits = ["apple", "banana", "orange"]

for index, fruit in enumerate(fruits):
    print(index, fruit)

for index, fruit in enumerate(fruits, start=1):
    print(index, fruit)

# Zip 

names = ["John", "Sarah", "Mike"]
ages = [25, 30, 28]

for name, age in zip(names, ages):
    print(name, age)

# Break 

for i in range(10):
    if i == 5:
        break 
    
    print(i) # 0, 1, 2, 3, 4

# Continue 

for i in range(6):
    if i == 3:
        continue 

    print(i) # 0, 1, 2, 4, 5

# Pass

for i in range(5):
    pass

# Nested loops 

for i in range(3):
    for j in range(2):
        print(i, j)


# For-else

for i in range(5):
    print(i)
else:
    print("Loop completed")

numbers = [10, 20, 30, 40]
target = 50

for number in numbers:
    if number == target:
        print("Target found")
        break 
else:
    print("Target not found")

# Accumulator pattern

numbers = [1, 2, 3, 4, 5]
total = 0

for number in numbers:
    total += number 

print(total) # 15 
