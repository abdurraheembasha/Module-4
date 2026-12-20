# File Handling in Python: Count Lines Not Starting with 'T'
## 🎯 AIM

To write a Python program that counts the number of lines in a text file `story.txt` that do **not** start with the alphabet `'T'`.

## 🧠 ALGORITHM

1. Open the file `story.txt` in read mode.
2. Initialize a counter `count` to zero.
3. Read each line of the file using a `for` loop.
4. Check whether the line does not start with `'T'` using `startswith()`.
5. If the condition is true, increment the counter by 1.
6. Print the final count.
7. End the program.

## 💻 PROGRAM

```python id="p7k2mx"
count = 0

with open("story.txt", "r") as file:
    for line in file:
        if not line.startswith('T'):
            count += 1

print(count)
```

## 📤 OUTPUT

*Example output (depends on the contents of `story.txt`):*

```text id="x4m9qa"
3
```

## ✅ RESULT

Thus, the Python program to count the number of lines that do not start with the alphabet `'T'` in the file `story.txt` was executed successfully.
