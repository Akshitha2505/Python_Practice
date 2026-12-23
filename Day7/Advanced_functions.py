'''
Advanced Functions:

Function as an object:In Python, functions are first-class objects. This means you can assign functions to variables, pass them as arguments, and return them from other functions.
def greet():
    print("Hello Python")
message = greet
message()

Nested functions:A function defined inside another function is called a nested function.
def outer():
    print("Outer function")
    def inner():
        print("Inner function")
    inner()
outer()

Closures:A closure is an inner function that remembers variables from its enclosing function, even after the outer function has finished executing.
def outer(message):
    def inner():
        print(message)
    return inner
result = outer("Hello Gowthami")
result()

Recursion:Recursion means a function calls itself.
Every correct recursive solution needs a base condition to stop the calls.
def factorial(n):
    if n == 0 or n == 1:
        return 1
    return n * factorial(n - 1)
print(factorial(5))

map() function:
map() applies a function to every element in an iterable.
suntax:map(function, iterable)

numbers = [1, 2, 3, 4, 5]
result = list(map(lambda x: x * 2, numbers))
print(result)

filter() function:
filter() selects elements that satisfy a condition.
numbers = [1, 2, 3, 4, 5, 6]
result = list(filter(lambda x: x % 2 == 0, numbers))
print(result)

reduce() function
reduce() repeatedly combines elements into one accumulated result.
It is available in the functools module.

from functools import reduce
numbers = [1, 2, 3, 4, 5]
result = reduce(lambda a, b: a + b, numbers)
print(result)

Decorators:A decorator modifies or extends the behaviour of a function without directly changing its original code.
Example:
def my_decorator(func):
    def wrapper():
        print("Before function")
        func()
        print("After function")
    return wrapper

@my_decorator
def greet():
    print("Hello")
greet()


'''