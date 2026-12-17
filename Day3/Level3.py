'''
 Print all prime numbers between 1 and 100.
n=int(input())
for i in range(2,n+1):
    for j in range(2,i//2+1):
        if i%j==0:
            break
    else:
        print(i)

 Check whether a number is a palindrome without converting it into a string.
n=int(input())
bkp=n
rev=0
while n >0:
    d=n%10
    rev=rev*10+d
    n=n//10
if rev==bkp:
    print('Pallindrome')
else:
    print('Not Pallindrome')

 Find the second-largest digit in a number.
n=int(input())
b=-1
s=-1
while n > 0:
    d=n%10
    if d > b:
        s=b
        b=d
    elif d < b and d > s:
        s=d

    n=n//10
print('Second largest:',s)


 Print this pattern:
*
**
***
****
*****
n=int(input())
for i in range(1,n+1):
    for j in range(1,i+1):
        print('*',end='')
    print()

 Print this pattern:
1
12
123
1234
12345
n=int(input())
for i in range(1,n+1):
    for j in range(1,i+1):
        print(j ,end='')
    print()
    
'''


    