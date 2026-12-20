# 🔤 Dictionary-Python Program to Sort a Dictionary by Keys and Values

This Python program demonstrates how to sort a dictionary:
- Alphabetically by keys
- Alphabetically by values

---

## 🎯 AIM

To write a Python program that sorts a dictionary's keys and values in alphabetical order.

## 🧠 ALGORITHM

1. Start the program.
2. Define a dictionary with key-value pairs.
3. Sort the dictionary by keys using `sorted(dictionary.items())`.
4. Convert the sorted items into a dictionary using `dict()`.
5. Sort the dictionary by values using `sorted()` with a lambda function.
6. Convert the sorted items into a dictionary using `dict()`.
7. Display the original and sorted dictionaries.
8. End the program.

## 💻 PROGRAM

```python
dictionary = {'b': 'banana', 'a': 'apple', 'c': 'cherry'}

sort_keys = dict(sorted(dictionary.items()))
sort_values = dict(sorted(dictionary.items(), key=lambda item: item[1]))

print("Original Dictionary:", dictionary)
print("Sorted by Keys:", sort_keys)
print("Sorted by Values:", sort_values)
```

## 📤 SAMPLE OUTPUT

```text
Original Dictionary: {'b': 'banana', 'a': 'apple', 'c': 'cherry'}
Sorted by Keys: {'a': 'apple', 'b': 'banana', 'c': 'cherry'}
Sorted by Values: {'a': 'apple', 'b': 'banana', 'c': 'cherry'}
```

## ✅ RESULT

Thus, the Python program to sort a dictionary by **keys and values in alphabetical order** was executed successfully.
