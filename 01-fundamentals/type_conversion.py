# Converting to integers

x = int("10")
y = int(9.99)
z = int(True)

print(x) # 10
print(y) # 9
print(z) # 1

# Converting to floats
x = float("3.14")
y = float(10)
z = float(True)

print(x) # 3.14
print(y) # 10.0
print(z) # 1.0

# Converting to strings 
x = str(100)
y = str(3.14)
z = str(False)

print(x)       # "100"
print(y)       # "3.14"
print(z)       # "False"
print(type(x)) # <class 'str'>

# Truthy values 
print(bool(1))       # True
print(bool(-5))      # True
print(bool("Hello")) # True 
print(bool([1, 2]))  # True

# Falsy Values 
print(bool(0))       # False
print(bool(0.0))     # False
print(bool(""))      # False 
print(bool(None))    # False
print(bool([]))      # False
print(bool({}))      # False
print(bool(()))      # False
print(bool(set()))   # False 

# Implicit type conversion

x = 10
y = 2.5 

result = x + y

print(result) # 12.5
print(type(result)) # <class 'float'>

# Explicit type conversion 

x = "10"
y = 5

result = int(x) + y 

print(result) # 15

# Invalid conversions 

# int("hello") # ValueError
# int("3.14")  # ValueError
# int(None)    # TypeError
# "10" + 5     # TypeError

# Valid alternative 
print(int(float("3.14"))) # 3 