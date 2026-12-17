'''
Print numbers from 1 to 100 using a loop.
USING FOR
n=int(input())
for i in range(1,n+1):
    print(i)

USING WHILE
n=int(input())
i=1
while(i<=n):
    print(i)
    i=i+1

Print all even numbers between 1 and 50.
USING FOR
n=int(input())
for i in range(1,n+1):
    if i%2==0:
        print(i)

USING WHILE
n=int(input())
i=1
while(i<=n):
    if i%2==0:
       print(i)
    i=i+1


Find the sum of all odd numbers between 1 and 100.
USING FOR
n=int(input())
for i in range(1,n+1):
    if i%2!=0:
        print(i)

USING WHILE
n=int(input())
i=1
while(i<=n):
    if i%2!=0:
        print(i)
    i=i+1

Print the multiplication table of a number entered by the user.
USING FOR
n=int(input())
for i in range(1,11):
    print(n ,'X',i,'=',n*i)

USING WHILE
n=int(input())
i=1
while i <=10:
    print(n,'X',i,'=',n*i)
    i=i+1

'''


