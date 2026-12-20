## Dictionary Operations in Python: Merging Two Dictionaries

## 🎯 AIM

To write a Python program that merges **two dictionaries** and combines their key-value pairs.

## 🧠 ALGORITHM

1. Define two dictionaries `dict1` and `dict2` with some key-value pairs.
2. Define a function `merge()` that merges the two dictionaries using the `**` unpacking operator.
3. If a key exists in both dictionaries, the value from `dict2` will overwrite the value from `dict1`.
4. Call the `merge()` function.
5. Print the merged dictionary.

## 💻 PROGRAM

```python
def merge(dict1, dict2):
    return {**dict1, **dict2}

dict1 = {'a': 1, 'b': 2}
dict2 = {'c': 3, 'd': 4}

print(merge(dict1, dict2))
```

## 📤 OUTPUT

```text
{'a': 1, 'b': 2, 'c': 3, 'd': 4}
```

## ✅ RESULT

Thus, the Python program to merge **two dictionaries** using the `**` unpacking operator was executed successfully.
