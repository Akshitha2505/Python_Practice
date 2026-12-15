s1=int(input('English:'))
s2=int(input('Telugu:'))
s3=int(input('Hindi:'))
s4=int(input('Maths:'))
s5=int(input('Science:'))
total_marks=500
obtained=s1+s2+s3+s4+s5
avg=obtained/5
per=(obtained/total_marks)*100
print('Total MArks obtained:',obtained)
print('Average of obtained Marks:',avg)
print('Percentage:',per)