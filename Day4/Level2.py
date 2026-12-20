'''
Remove all spaces from a string

s=input()
res=s.replace(' ','')
print(res)

------------

s=input()
res="".join(s.split())
print(res)

Replace spaces with underscores.

s=input()
res=s.replace(' ','_')
print(res)

Remove vowels from a string.

s=input()
res=''
for ch in s:
    if ch.lower() not in 'aeiou':
        res=res+ch
print(res)

Find the frequency of a particular character.

s=input().lower()
ch=input()
print(ch,':',s.count(ch))

Find the frequency of every character.

s=input()
for ch in set(s):
    print(ch,':',s.count(ch))

-----------

s=input().lower()
visited=''
for ch in s:
    if ch not in visited:
        print(ch,':',s.count(ch))
        visited+=ch

Check whether a string starts with a particular character.

s=input()
ch=input()
if s.startswith(ch):
    print('YES',s)
else:
    print('No',s)

Check whether a string ends with a particular character.

s=input()
ch=input()
if s.endswith(ch):
    print('Yes',s)
else:
    print('No',s)
    
'''


