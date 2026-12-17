'''
Find the factorial of a number.
USING FOR
n=int(input())
fact=1
for i in range(1,n+1):
    fact=fact*i
print(fact)

USING WHILE
n=int(input())
fact=1
i=n
while(i>0):
    fact=fact*i
    i=i-1
print(fact)

 Reverse a number using a while loop.
n=int(input())
rev=0
while(n > 0):
    d=n%10
    rev=rev*10+d
    n=n//10
print(rev)

 Count the number of digits in a number.
 n=int(input())
cnt=0
while (n>0):
    d=n%10
    cnt=cnt+1
    n=n//10
print(cnt)

 Find the sum of digits of a number.
 n=int(input())
s=0
while n > 0:
    d=n%10
    s=s+d
    n=n//10
print(s)

 Check whether a number is prime.
n=int(input())
if n <=1:
    print('Not prime')
else:
    for i in range(2,n//2+1):
        if n%i==0:
            print('Not Prime')
            break
    else:
        print('Prime')

 Check whether a number is an Armstrong number.
 n=int(input())
bkp=n
s=0
p=len(str(bkp))
while n >0:
    d=n%10
    s=s+d**p
    n=n//10
if s==bkp:
    print('Armstrong')
else:
    print('Not Armstrong')
    
 '''




