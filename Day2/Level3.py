'''Triangle validity
a=int(input())
b=int(input())
c=int(input())
if a+b>c or a+c>b or b+c>a:
    print('Valid')
else:
    print('Invalid')

Triangle classification
a=int(input())
b=int(input())
c=int(input())
if a<=0 or b<=0 or c<=0:
    print('Invalid sides')
elif a+b<=c or a+c <=b or b+c<=a:
    print('Not a Triangle')
elif a==b==c:
    print('Equilateral Triangle')
elif a==b or b==c or a==c:
    print('Isosceles Triangle')
elif a!=b and b!=c and a!=c:
    print('Scalene Triangle')

Login authentication
username='admin'
password='python123'
name=input()
pas=input()
if name == username and pas==password:
    print('Login Successful!')
else:
    print('Invalid Credentials')

Find the second greatest among three distinct numbers.
a=int(input())
b=int(input())
c=int(input())
if a>b and a>c:
    if b>c:
        second=b
    else:
        second=c
elif b>a and b> c:
    if a>c:
        second=a
    else:
        second=c
else:
    if a>b:
        second=a
    else:
        second=b
print('Second Greatest:',second)

ATM withdrawal validation
balance=10000
withdraw=int(input())
if withdraw <= 0:
    print('Must be positive')
elif withdraw%100!=0:
    print('Must be multiple by 100')
elif withdraw >balance:
    print('Unsufficient balance')
else:
    balance=balance-withdraw
    print('Withdrawal Successfull!')
    print('Remaining Balance:',balance)

'''




    

