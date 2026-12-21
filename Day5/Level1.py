'''
Find the sum of all elements in a list without using sum().
without using sum()
lst=list(map(int,input().split()))
s=0
for i in lst:
    s=s+i
print(s)

With using Sum()
lst=list(map(int,input().split()))
res=sum(lst)
print(res)

Find the largest and smallest elements without using max() and min().

Without using max() and min()
lst=list(map(int,input().split()))
l=lst[0]
s=lst[0]
for i in lst:
    if i > l:
        l=i
    if i<s:
        s=i
print('Largest:',l)
print('Smallest:',s)

Using min() and  max()
lst=list(map(int,input().split()))
print('Largest:',max(lst))
print('Smallest:',min(lst))

Count even and odd numbers in a list.

lst=list(map(int,input().split()))
evn_cnt=0
odd_cnt=0
for i in lst:
    if i%2==0:
        evn_cnt+=1
    elif i%2!=0:
        odd_cnt+=1
print('Even:',evn_cnt)
print('Odd:',odd_cnt)

Remenber:Using count() we can not count the Numbers in list whether even or odd we can only check how many times the particular character occures in the list


Reverse a list without using reverse() or slicing.

without using reverse() or slicing
lst=list(map(int,input().split()))
rev=[]
for i in range(len(lst)-1,-1,-1):
    rev.append(lst[i])
print('Original:',lst)
print('Reversed:',rev)

using reverse()
lst=list(map(int,input().split()))
lst.reverse()
print(lst)

using slicing
lst=list(map(int,input().split()))
res=lst[::-1]
print(res)

Remove duplicate elements from a list.

normal way
lst=list(map(int,input().split()))
res=[]
for i in lst:
    if i not in res:
        res.append(i)
print(res)

Using set and again convert to list
lst=list(map(int,input().split()))
res=list(set(lst))
print(res)

'''


