'''
Create a decorator that prints the execution time of a function.

import time
def execution_time(func):
    def wrapper():
        start=time.time()
        func()
        end=time.time()
        print('Execution Time:",end - start ,"seconds")
    return wrapper
@execution_time
def display():
    time.sleep(2)
    print("Hello Python")
display()

Create a decorator that checks whether a user is authenticated before executing a function.

def authentication(func):
    def wrapper(is_logged_in):
        if is_logged_in:
            return func()
        else:
            print('Please login first!')
    return wrapper 
@authentication
def dashboard():
    print('Welcome to Dashboard")
dashboard(True)
dashboard(False)

Create a decorator that counts how many times a function is called.

def count_calls(func):
    count=0
    def wrapper():
        nonlocal count
        count +=1
        print('Function called:',count,'times')
        func()
    return wrapper
@count_calls
def greet():
    print('Hello!')
greet()
greet()
greet()

Write a recursive function to find the sum of digits of a number.

def sum_digits(n):
    if n==0:
        return 0
    return (n%10)+sum_digits(n//10)
numbers=1234
result=sum_digits(number)
print(result)

Write a function that accepts *args and returns the second-largest distinct number.

def second_largest(*args):
    unique_numbers=set(args)
    numbers=sorted(unique_numbers,reverse=True)
    if len(numbers)<2:
        return "Second largest number does not exist"
    return numbers[1]
result=second_largest(10,20,30,40,30)
print(result)

'''