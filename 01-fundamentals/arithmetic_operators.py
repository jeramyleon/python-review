# Basic arthmetic operators 

a = 10
b = 3

print(a + b) # 13 - Addition
print(a - b) # 7 - Subtraction
print(a * b) # 30 - Multiplication
print(a / b) # 3.333... - Division

# Floor division

print(10 // 3) # 3
print(15 // 4) # 3
print(-10 // 3) # -4
print(10 // 2) # 5

# Modulo 

print(10 % 3) # 1
print(15 % 4) # 3
print(10 % 2) # 0

number = 7 

print(number % 2 == 0) # False
print(number % 2 != 0) # True 

# Exponentiation 

print(2 ** 3) # 8
print(5 ** 2) # 25
print(10 ** 8) # 1
print(25 ** 0.5) # 5.0

# Augmented assignment 

x = 10

x += 5 
print(x) # 15

x -= 3
print(x) # 12 

x *= 2 
print(x) # 24

x //= 4
print(x) # 6

x %= 4
print(x) # 2

x **= 3 
print(x) # 8

x /= 2
print(x) # 4.0

count = 0

count += 1 
print(count) # 1

count -= 1
print(count) # 0

# Operator precedence 

print(2 + 3 * 4)   # 14
print((2 + 3) * 4) # 20
print(2 ** 3 * 2)  # 16
print(10 - 4 + 2)  # 8
print(2 ** 3 ** 2) # 512

# Invalid arithmetic operations

# print(10 / 0)  # ZeroDivisionError
# print(10 // 0) # ZeroDivisionError
# print(10 % 0)  # ZeroDivisionError

