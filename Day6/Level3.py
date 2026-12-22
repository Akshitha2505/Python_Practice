'''
Write a recursive function to calculate factorial.

def factorial(n):
    if n == 0 or n == 1:
        return 1
    return n * factorial(n - 1)


n = int(input("Enter a number: "))
print("Factorial:", factorial(n))

Write a recursive function to calculate the nth Fibonacci number.

def fibonacci(n):
    if n == 0:
        return 0
    elif n == 1:
        return 1

    return fibonacci(n - 1) + fibonacci(n - 2)


n = int(input("Enter position: "))
print("Fibonacci:", fibonacci(n))

Write a function using *args to find the average of numbers.

def average(*args):
    total = sum(args)
    count = len(args)

    return total / count


print("Average:", average(10, 20, 30, 40, 50))

Write a function using **kwargs to display employee details.

def employee_details(**kwargs):
    for key, value in kwargs.items():
        print(key, ":", value)


employee_details(
    name="Akshitha",
    age=22,
    role="Python Developer",
    salary=30000,
    department="IT"
)

Write a function that accepts a list and returns a dictionary containing even and odd numbers separately.

def even_odd(lst):
    result = {
        "Even": [],
        "Odd": []
    }

    for i in lst:
        if i % 2 == 0:
            result["Even"].append(i)
        else:
            result["Odd"].append(i)

    return result


lst = list(map(int, input("Enter numbers: ").split()))

print(even_odd(lst))
'''