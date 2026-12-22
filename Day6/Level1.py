'''
Write a function to add two numbers.

def add(a,b):
    return a+b
a=int(input())
b=int(input())
print(add(a,b))

Write a function to check whether a number is even or odd.

def evn_odd(n):
    if n%2==0:
        return "even"
    elif n%2!=0:
        return "odd"
    else:
        return "zero"
n=int(input())
print(evn_odd(n))

Write a function to find the greatest of three numbers.

def grt_three(a,b,c):
    big=0
    if a >b and a>c:
        big=a
    elif b>a and b >c:
        big=b
    else:
        big=c
    return big
a=int(input())
b=int(input())
c=int(input())
print(grt_three(a,b,c))

Write a function to calculate the factorial of a number.

def factorial(n):
    fact=1
    for i in range(n,0,-1):
        fact=fact*i
    return fact
n=int(input())
print(factorial(n))

Write a function to check whether a string is a palindrome.

def is_pallindrome(n):
    bkp=n
    rev=0
    while (n>0):
        d=n%10
        rev=rev*10+d
        n=n//10
    if rev==bkp:
        return "Pallindrome"
    else :
        return "Not Pallindrome"
n=int(input())
print(is_pallindrome(n))

'''