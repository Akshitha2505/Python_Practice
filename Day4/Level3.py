'''
Check whether two strings are anagrams.
Example: listen, silent → Anagram.

s1=input()
s2=input()
if sorted(s1)==sorted(s2):
    print('Anagrams')
else:
    print('Not Anagrams')

without using sorted()
s1=input().lower()
s2=input().lower()

if len(s1)!=len(s2):
    print('Not Anagrams')
else:
    for ch in s1:
        if s1.count(ch) != s2.count(ch):
            print('Not Anagrams')
            break
    else:
        print('Anagrams')

Find the first non-repeating character.
Example: swiss → w.

s=input()
res=''
for ch in s:
    if s.count(ch)==1:
        print(ch)
        break
else:
    print('No non repeated characters')

using nested loops
s=input().lower()

for i in range(len(s)):
    cnt=0
    for j in range(len(s)):
        if s[i]==s[j]:
           cnt=cnt+1
    if cnt==1:
        print(s[i])
        break
else:
    print('No non repeated character')

Find the longest word in a sentence.
Example: Python is very powerful → powerful.

using split() and len()
s=input()
words=s.split()
longest=''
for word in words:
    if len(word)> len(longest):
        longest=word
print('Longest word:',longest)

without using split()
s=input()
word=''
longest=''

for ch in s +' ':
    if ch!=" ":
        word=word+ch
    else:
        if(len(word)> len(longest)):
            longest=word
        word=''
print('Longest Word:',longest)
'''



