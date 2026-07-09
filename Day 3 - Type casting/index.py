# 1. Implicit type conversion
a = 10
b = 2.5
result = a + b
print(result) #output is a float, python automatically converts it

# 2. Explicit type conversion 
# int()
# float()
# str()
# bool()
# list()
# tuple()
# set()

# int() => covert a value to an integer 
# x = '100'
# print(int(x))
# print(type(int(x)))

# float() => conver a value to a float 
# x = 10
# print(float(x))
# print(type(float(x)))

# str() => convert a value into a string
# x = 25
# print(str(x)) 
# print(type(str(x)))

# bool() => convert a value into a boolean 
# print(bool(1))
# print(bool(0))
# print(bool(""))
# print(bool("hi"))
# print(bool())

#list() => convert an iterable to a list
# text = "python"
# new_list = list(text)
# print(new_list)

# tuple to list
# num = (1, 3, 5, 2)
# num_list = list(num)
# print(num_list)

# set to list
# num_set = { 1, 4, 7, 3}
# number_list = list(num_set)
# print(number_list)

#tuple() => convert an iterable into a tuple
# num = [10, 20, 30]
# print(tuple(num))
# print(type(tuple(num)))

# set() => convert an iterable to a set(remove duplicates)
num = [2 ,3, 5, 30, 5, 3, 15]
print(set(num))
print(type(set(num)))
