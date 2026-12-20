'''
Find the length of a string without using len().

s=input()
l=0
for ch in s:
    l=l+1
print(l)

Convert a string into uppercase and lowercase.

s=input()
print('Lowercase:',s.lower())
print('Uppercase:',s.upper())

Reverse a string without using slicing.

s=input()
rev=''
for ch in s:
    rev=ch+rev;
print(rev)

Count vowels and consonants in a string.

s=input()
cnt=0
for ch in s:
    if ch.lower() in 'aeiou':
        cnt=cnt+1
print('Vowel count:',cnt)

Count the number of spaces in a string.

s=input()
cnt=0
for ch in s:
    if ch == ' ':
        cnt=cnt+1
print(cnt)

'''


