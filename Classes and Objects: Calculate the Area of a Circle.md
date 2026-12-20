# Classes and Objects in Python: Calculate the Area of a Circle

## 🎯 AIM

To write a Python program that calculates the **area of a circle** based on the radius provided by the user. This program uses a class named `cse` and a method `mech` to perform the calculation.

## 🧠 ALGORITHM

1. Get the radius of the circle from the user.
2. Define a class named `cse`.
3. Define a method named `mech` inside the class.
4. Calculate the area using the formula: Area = pi × radius × radius.
5. Create an object of the class and call the `mech` method.
6. Print the calculated area.

## 💻 PROGRAM

```python
import math

class cse:
    def mech(self, r):
        area = math.pi * r * r
        print(area)

r = float(input())
obj = cse()
obj.mech(r)
```

## 📤 OUTPUT

```text
5
78.53981633974483
```

## ✅ RESULT

Thus, the Python program to calculate the **area of a circle** using a class `cse` and method `mech` was executed successfully.
