# Equality 

print(10 == 10)           # True 
print(10 == 5)            # False 
print("hello" == "hello") # True 
print(10 == "10")         # False 
print(10 == 10.0)         # True 

# Inequality 

print(10 != 5)            # True 
print(10 != 10)           # False 
print("hello" != "Hello") # True

# Greater than or less than 

a = 10 
b = 5 

print(a > b) # True 
print(a < b) # False 
print(b < a) # True
print(a > a) # False 

# Greater than or equal to
# Less than or equal to 

print(10 >= 5)  # True 
print(10 >= 10) # True 
print(5 >= 10)  # False

print(5 <= 10)  # True 
print(10 <= 10) # True 
print(15 <= 10) # False

# Chained comparisons 

x = 15 

print(10 < x < 20)   # True
print(1 < x < 10)    # False 
print(10 <= x <= 15) # True 

# String comparisons

print("apple" < "banana") # True 
print("cat" > "car")      # True 
print("A" < "a")          # True 
print("app" < "apple")    # True

print(ord("A")) # 65
print(ord("a")) # 97

# Equality vs. identity

a = [1, 2, 3]
b = [1, 2, 3]
c = a 

print(a == b) # True
print(a is b) # False 

print(a == c) # True
print(a is c) # True

print(a is not b) # True

# Checking for none

result = None

print(result is None)     # True
print(result is not None) # False

# Invalid comparisons

# print(10 > "5")  # TypeError
# print(10 < None) # TypeError

# Valid alternative 

print(10 > int("5")) # True 
