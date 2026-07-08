# 1.---------- Arithmetic operators -----------
# Addition 
# a = 10
# b = 5
# print( a + b )

# Substraction 
# a = 10
# b = 5
# print( a - b )

# Multiplication 
# a = 10
# b = 5
# print( a * b )

# Division 
# a = 10
# b = 5
# print( a / b )

# Modulus 
# a = 10
# b = 5
# print( a % b )

# Exponenential 
# a = 10
# b = 5
# print( a ** b )

# Floor division 
# a = 10
# b = 5
# print( a // b )

# 2.---------- Comparison operators -----------

# Equal to (==) 
print(10 == 10)

# Not equal to (!=)
print(10 != 10)

# Greater than (>)
print(10 > 5)

# Less than (<)
print(10 < 5)

# Less than or equal to (<=)
print(5 <= 5)

# Greater than or equal to (>=)
print(5 >= 5)

# 3. ------------ Assignment Operator -----------
x = 10
x += 5   # 15
x -= 2   # 13
x *= 2   # 26
x /= 2   # 13.0
print(x)

# 4. ------------ Logical Operator -----------
# and 
print( 10 == 5 and 10 == 10)
print( 10 == 10 and 10 == 10)

# or 
print( 10 == 5 or 10 == 10)
print( 10 == 10 or 10 == 10)
print( 10 == 5 or 20 == 15)

# not 
print(not 10 == 10)
print(not True)
print(not False)

# 5. ------------ Membership Operator  => returns True or False
# in  - check membership in a sequence(list , string)
text = "python"
print("py" in text)
print("o" in text)
print("z" in text)
print("P" in text)

fruit = ['apple', 'mango', 'cherry', 'kiwi']
print('kiwi' in fruit)
print('orange' in fruit)

# not in 
string = 'hello'
print('lo' not in string)
print('le' not in string)

# 6. ------------ Identity Operator => checks memory location
# is 
a = [10 , 20]
b = [10 , 20]
print(a == b)   # ==checking values
print(a is b)   

c = [10 , 20]
d = c
print(c is d)

# is not 
print(c is not d)
print(a is not b)






