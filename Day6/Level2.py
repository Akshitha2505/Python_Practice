'''
Write a function to find the sum of digits of a number.

def digit_sum(n):
    s=0
    while n>0:
        d=n%10
        s=s+d
        n=n//10
    return s
n=int(input())
print(digit_sum(n))

Write a function to check whether a number is prime.

def is_prime(n):
    if n < 2:
        return 'Not Prime'
    else:
        for i in range(2,n//2):
            if n%i==0:
                return "Not Prime"

    return "Prime"
n=int(input())
print(is_prime(n))

Write a function to return the second-largest element in a list.

def second_largest(lst):
    second=0
    first=0
    for i in lst :
        if i > first:
            second=first
            first=i
    return second
lst=list(map(int,input().split()))
print(second_largest(lst))

Write a function to count vowels in a string.

def vowels_cnt(s):
    cnt=0
    for ch in s:
        if ch.lower() in 'aeiou':
            cnt=cnt+1
    return cnt
s=input()
print(vowels_cnt(s))

Write a function to remove duplicates from a list while preserving order.

def remove_dup(lst):
    res=[]
    for i in lst:
        if i not in res:
            res.append(i)
    return res
lst=list(map(int,input().split()))
print(remove_dup(lst))
'''


