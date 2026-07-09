# List 
# my_list = [1, 2, 3, 4, 5]
# mixed_list = [1, 'hello', 3.14, True]
# empty_list = []
# nested_list = [1, [2, 3], 4]

mixed_list = [1, 'hello', 3.14, True]
# access list
print(mixed_list[1])

#update list
mixed_list[0] = 100
print(mixed_list)

nested_list = [1, [2, [10, 20], 3], 4]
# accessing nested list 
print(nested_list[1][1][0])
print(nested_list[1][0])

# List Methods 
# fruits = ['apple', 'banana', 'mango']
# len => used to find lists length 
# print(len(fruits))

# 1. append(item) =>  Add single element at the end
# fruits.append('kiwi')
# print(fruits)

# 2. extend(iterable) =>  Add multiple items at the end
# list, tuple , set , string => iterables 
# fruits.extend(['orange', 'kiwi'])
# print(fruits)

# 3. insert(index, item) - Insert item at specific position 
# fruits.insert(1, 'grapes')
# print(fruits)

# 4. remove(item) - remove first occurence 
# fruits = ['kiwi', 'apple', 'banana', 'mango', 'apple']
# fruits.remove('apple')
# print(fruits)

# 5. index 
# fruits = ['apple', 'banana', 'mango']
# print(fruits.index('mango'))

# 6. pop(index) => remove and return element 
# fruits = ['apple', 'banana', 'mango']
# print(fruits.pop(1)) # print removed element
# fruits.pop() => without index it will remove last item
# print(fruits)

# 7. sort() - sort in place 
# num = [2,5,7,9,3]
# num.sort()
# print(num)

# reverse sorting 
# num = [2,5,7,9,3]
# num.sort(reverse = True)
# print(num)

# fruits = ['apple', 'banana', 'orange', 'mango']
# fruits.sort()
# print(fruits)

# 8. reverse() - reverse order 
# num = [2,5,7,9,3]
# num.reverse()
# print(num)

# fruits = ['apple', 'banana', 'orange', 'mango']
# fruits.reverse()
# print(fruits)

# 9. clear() - remove all elements 
# num = [2,5,7,9,3]
# num.clear()
# print(num)

# 10. copy => creates a shallow copy 
# num = [2,3,7,8,3]
# new_list = num.copy()
# print(new_list)
