# Logical AND 

print(True and True)   # True 
print(True and False)  # True 
print(False and True)  # True
print(False and False) # False 

age = 27
has_license = True 

can_drive = age >= 18 and has_license

print(can_drive) # True

# Logical OR 

print(True or True)   # True 
print(True or False)  # True
print(False or True)  # True 
print(False or False) # False 

is_admin = False 
is_owner = True

has_access = is_admin or is_owner 

print(has_access) # True 

# Logical NOT 

print(not True)  # False 
print(not False) # True

is_logged_in = False 

print(not is_logged_in) # True 

# Combining logical operators 

age = 27 
has_ticket = True 
is_banned = False 

can_enter = age >= 18 and has_ticket and not is_banned 

print(can_enter) # True 

# Operator precedence 

print(True or False and False)   # True 
print((True or False) and False) # False 

print(not True or True)   # True 
print(not (True or True)) # False

# Short circuit evaluation 

print(False and (10 / 0)) # False 
print(True or (10 / 0))   # True

denominator = 0

result = denominator != 0 and 10 / denominator > 2 

print(result) # False 

# AND returns the first falsy operand. 
# or the last operand if all are truthy. 

print(0 and 10)       # 0
print(5 and 10)       # 10
print("" and "Hello") # ""

# OR returns the first truthy operand,
# or the lst operand if all are falsy. 

print(0 or 10)       # 10
print(5 or 10)       # 5 
print("" or "Hello") # Hello

print(not 0)       # True
print(not "Hello") # False 
print(not [])      # True

# Default values 

username = ""

display_name = username or "Guest"

print(display_name) # Guest 

quantity = 0 

result = quantity or 10 

print(result) # 10

# De Morgan's laws 

a = True 
b = False 

print(not (a and b))  # True 
print(not a or not b) # True 

print(not (a or b))    # False 
print(not a and not b) # False

