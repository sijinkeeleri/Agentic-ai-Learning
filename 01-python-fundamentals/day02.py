# Lists, Tuples, Dictionaries & Sets

# Lists
my_list = [1, 2, 3, 4, 5]
print("Original List:", my_list)
# append an element to the list
my_list.append(6)
print("List after appending 6:", my_list)

# remove an element from the list

my_list.remove(3)
print("List after removing 3:", my_list)

# insert an element at specific position

my_list.insert(2, 7)
print("List after inserting 7 at index 2:", my_list)

# pop an element from the list
pop_element = my_list.pop()
print("popped element:", pop_element)
print("List after popping an element:", my_list)

# sort the list
my_list.sort()
print("Sorted List:", my_list)


# Tuples
my_tuple = (1, 2, 3, 4, 5)
print("Original Tuple:", my_tuple)
# access elements
print("Element at index 2:", my_tuple[2])
# slicing
print("Sliced Tuple (1:4):", my_tuple[1:4])
# Tuples are immutable
try:
    my_tuple[2] = 10
except TypeError as e:
    print("Error:", e)

# Dictionaries
my_dict = {"name": "Alice", "age": 25, "city": "New York"}
print("Original Dictionary:", my_dict)
# access elements
print("Name:", my_dict["name"])
# add a new key-value pair
my_dict["country"] = "USA"
print("Dictionary after adding country:", my_dict)
# remove a key-value pair
del my_dict["age"]
print("Dictionary after removing age:", my_dict)

# keys and values in dictionary
print("Keys:", my_dict.keys())
print("Values:", my_dict.values())

# Nested dictionaries

nested_dict = {
    "person1": {"name": "Alice", "age": 25},
    "person2": {"name": "Bob", "age": 30}
}
print("Nested Dictionary:", nested_dict)

# Sets

my_set = {1, 2, 3, 4, 5}
print("Original Set:", my_set)
# add an element to the set
my_set.add(6)
print("Set after adding 6:", my_set)
# remove an element from the set
my_set.remove(3)
print("Set after removing 3:", my_set)
# check if an element is in the set
print("Is 4 in the set?", 4 in my_set)

# union of sets
another_set = {4, 5, 6, 7, 8}
print("Another Set:", another_set)
union_set = my_set.union(another_set)
print("Union of sets:", union_set)

# intersection of sets
intersection_set = my_set.intersection(another_set)
print("Intersection of sets:", intersection_set)

# difference of sets
difference_set = my_set.difference(another_set)
print("Difference of sets (my_set - another_set):", difference_set)
# symmetric difference of sets
# is the set of elements that are in either of the sets but not in their intersection
symmetric_difference_set = my_set.symmetric_difference(another_set)
print("Symmetric difference of sets:", symmetric_difference_set)

