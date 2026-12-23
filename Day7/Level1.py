'''
Write a function to calculate the square of every number in a list using map().

def square(n):
    return n ** 2
numbers = [1, 2, 3, 4, 5]
result = list(map(square, numbers))
print(result)

Use filter() to extract all even numbers from a list.

def is_even(n):
    return n % 2 == 0
numbers = [1, 2, 3, 4, 5, 6, 7, 8]
result = list(filter(is_even, numbers))
print(result)

Use reduce() to calculate the product of all list elements.

from functools import reduce
numbers = [1, 2, 3, 4, 5]
result = reduce(lambda a, b: a * b, numbers)
print(result)

Write a recursive function to calculate the sum of numbers from 1 to N.

def sum_numbers(n):
    if n == 0:
        return 0
    else:
        return n + sum_numbers(n - 1)
n = 5
result = sum_numbers(n)
print(result)

Write a recursive function to reverse a string.

def reverse_string(s):
    if len(s)==0:
        return s
    else:
        return reverse_string(s[1:])+s[0]
string='Python'
result=reverse_string(string)
print(result)

'''