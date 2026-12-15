a=int(input('a:'))
b=int(input('b:'))

print('Before:',a,b)
a,b=b,a
print('After:',a,b)