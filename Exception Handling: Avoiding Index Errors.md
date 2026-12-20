# Exception Handling in Python: Avoiding Index Errors

## 🎯 AIM

To write a Python program that handles an **IndexError** when trying to access an element beyond the available range of a list.

## 🧠 ALGORITHM

1. Define a list `list1` with some integer elements.
2. Use a `try-except` block.
3. In the `try` block, access an index that is out of range (e.g., `list1[5]`).
4. In the `except` block, catch the `IndexError`.
5. Print the message `"You're out of list range"`.
6. End the program.

## 💻 PROGRAM

```python id="w9zj3a"
list1 = [10, 20, 30, 40, 50]

try:
    print(list1[5])
except IndexError:
    print("You're out of list range")
```

## 📤 OUTPUT

```text id="q2m8vn"
You're out of list range
```

## ✅ RESULT

Thus, the Python program to handle **IndexError** using the `try-except` block was executed successfully.
