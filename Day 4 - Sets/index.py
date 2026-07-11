# Creating sets
# my_set = {1, 2, 3, 4, 5}
# mixed_set = {1, 'hello', 3.14, True}
# empty_set = set() # {} creates dict, not set
# form_list = set([1, 2, 2, 4]) # {1, 2, 3}

# my_set = { 1, 5.78, 3, 3, 1, 'hello', False, 60}
# print(my_set)

# set methods 
# -----------
# 1. add(item) - Add single element 
# my_set = {1, 2, 3, 4, 5}
# my_set.add(100)
# print(my_set)

# 2. remove(item) - remove element(eror if not found)
# my_set = {1, 2, 3, 4, 5}
# my_set.remove(5)
# print(my_set)

# 3. discard(item) - remove element (no error if not found)
# my_set = {1, 2, 3, 4, 5}
# my_set.discard(15)
# print(my_set)

# 4. union(set2) - combine two sets 
my_set1 = {1, 2, 3, 4, 5}
my_set2 = {10, 20, 30, 4, 50}
new_set = my_set1.union(my_set2)
print(new_set)




