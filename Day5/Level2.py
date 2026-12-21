'''
Find the second-largest distinct element in a list.

lst=list(map(int,input().split()))
second_largest=0
largest=0
for i in lst:
    if i > largest:
        second_largest=largest
        largest=i
print(second_largest)

Find the frequency of every element in a list.

lst=list(map(int,input().split()))
visited=[]
for i in lst:
    if i not in visited:
        print(i,':',lst.count(i))
        visited.append(i)

Separate even and odd numbers into two different lists.

lst=list(map(int,input().split()))
evn_lst=[]
odd_lst=[]
for i in lst:
    if i%2==0:
        evn_lst.append(i)
    else:
        odd_lst.append(i)
print('Even:',evn_lst)
print('Odd :',odd_lst)

Merge two lists and sort the result without using sort().

Without using sort()#Bubble sort techinique
lst1=list(map(int,input().split()))
lst2=list(map(int,input().split()))
lst=lst1+lst2
for i in range(len(lst)):
    for j in range(0,len(lst)-i-1):
        if lst[j]>lst[j+1]:
            lst[j],lst[j+1]=lst[j+1],lst[j]
print("Merged and sorted list:",lst)  

with sort()
lst1=list(map(int,input().split()))
lst2=list(map(int,input().split()))
lst=lst1+lst2
lst.sort()
print(lst)

Find common elements between two lists.

lst1=list(map(int,input().split()))
lst2=list(map(int,input().split()))
lst=[]
for i in lst1:
    for j in lst2:
        if i in lst2 :
            if i not in lst:
               lst.append(i)
print(lst)

using set method
lst1=list(map(int,input().split()))
lst2=list(map(int,input().split()))
common=list(set(lst1)& set(lst2))
print(common)

Move all zeros to the end of a list.

lst=list(map(int,input().split()))
for i in lst:
    if i == 0:
        lst.remove(i)
        lst.append(i)
print(lst)

without using remove()
lst=list(map(int,input().split()))
res=[]

for i in lst:
    if i!=0:
        res.append(i)
for i in lst:
    if i ==0:
        res.append(i)
print(res)

using count()
lst=list(map(int,input().split()))
zeros=lst.count(0)

res=[]

for i in lst:
    if i!=0:
        res.append(i)
res.extend([0]*zeros)
print(res)

Another way
lst=list(map(int,input().split()))
res=[]
for i in lst:
    if i ==0:
        res.append(i)
        lst.remove(i)
lst.extend(res)
print(lst)


Rotate a list to the right by K positions.

USing loops
lst=list(map(int,input().split()))
k=int(input('Enter positions to move:'))
for i in range(k):
    x=lst.pop()
    lst.insert(0,x)

print(lst)

using slicing
lst=list(map(int,input().split()))
k=int(input('Enter positions to move:'))

k=k%len(lst)
res=lst[-k:]+lst[:-k]
print(res)
'''







