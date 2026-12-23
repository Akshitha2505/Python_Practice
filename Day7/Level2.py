'''
Write a function that accepts another function as an argument.

def add(a,b):
    return a+b
def calculate(func,x,y):
    return func(x,y)
result=calculate(add,10,20)
print(result)

Create a closure that remembers a student's name and prints it.

def student(name):
    def display():
        print('Student Name:",name)
    return display
result=student('Akshitha')
result()

Write a recursive function to calculate Fibonacci numbers.

def fibonacci(n):
    if n <=1:
        return n
    return fionacci(n-1)+fibonacci(n-2)
n=7
for i in range(n):
    print(fibonacci(i),end=" ")

Use map() to convert a list of strings into uppercase.

words=["python","java","sql","django"]
result=list(map(str.upper,words))
print(result)

Use filter() to extract prime numbers from a list.

def is_prime(n):
    if n<2:
        return False
    for i in range(2,n):
        if n%i==0:
            return False

    return True
numbers=[1,2,3,4,5,6,7,8,9,10,11,13]
result=list(filter(is_prime,numbers))
print(result)

'''
