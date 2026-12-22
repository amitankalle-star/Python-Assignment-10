num = int(input("Enter a number: "))

factorial = 1

if num < 0:
    print("Factorial does not exist for negative numbers.")
elif num == 0:
    print("1")
else:
    for i in range(1, num + 1):
        factorial *= i
    print(factorial)


# Output:

# C:\Users\amita\OneDrive\Desktop\Python Assignments\Assignment 10>python Q3-FactorialNumber.py
# Enter a number: 5
# 120