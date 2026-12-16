'''Find the greatest among three numbers.
a=int(input())
b=int(input())
c=int(input())
if a>b and a>c :
    print('Greatest',a)
elif b>a and b>c:
    print('Greatest',b)
else:
    print('Greatest',c)

Student grading system
marks=int(input('Enter Marks:'))
if marks >=90 and marks <=100:
    print('A')
elif marks >=80 and marks <=89:
    print('B')
elif marks >=70 and marks <=79:
    print('C')
elif marks >=50 and marks <=69:
    print('D')
elif marks <=50 and marks >=0:
    print('Fail')
elif marks < 0:
    print('Negative numbers Not allowed')

Leap year or not
year=int(input('Enter year:'))
if year%400==0 or year%4==0:
    print('Leap Year')
else:
    print('Non Leap YEar')

Electricity bill calculation
units=int(input('Enter:'))
if units < 0:
    print('Invalid')
elif units <=100:
    f_bill=units*2
    s_bill=0
    r_bill=0
elif units <=200:
    f_bill=100*2
    s_bill=(units-100)*3
    r_bill=0
else:
    f_bill=100*2
    s_bill=100*3
    r_bill=(units-200)*5

print('First 100 units =',f_bill)
print('Second 100 units=',s_bill)
print('Remaining bill =',r_bill)
print('Toal Bill=',f_bill+s_bill+r_bill)

Check character type
ch=input()
o=ord(ch)
if o>=65 and o <=90:
    print('Uppercase')
elif o>=97 and o <=122:
    print('Lowercase')
elif ch in '1234567890':
    print('Digits')
else:
    print('Special')
    
'''


