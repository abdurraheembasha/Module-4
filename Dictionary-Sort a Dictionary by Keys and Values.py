my_dict = {'banana': 'yellow', 'apple': 'red', 'grape': 'purple', 'cherry': 'crimson'}

by_keys = dict(sorted(my_dict.items()))
by_values = dict(sorted(my_dict.items(), key=lambda item: item[1]))

print("Original Dictionary:", my_dict)
print("Sorted by Keys:", by_keys)
print("Sorted by Values:", by_values)
