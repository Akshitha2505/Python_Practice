'''
List:
List is a mutable data structure ,it follows insertion order and it allows duplicate values and different type of data types.
It also supports Indexing both positive and Negative Indexing .


List methods:
append()-->adds on  element at last
extend()-->add multiple elements
insert()-->insert at position
remove()-->removes specific value
pop()--> removes by index and returns the value
clear()-->removes all elements
index()-->find element index
count()-->count the occurences
sort()-->sort original list
reverse()-->reverse original list
copy()-->create ashallow copy



list operations:
a=[10,20,30]
b=[40,50]

print(a+b)#concatenation
print(a*2)#repetation
print(20 in a)#membership
print(len(a))#length
print(max(a))#maximum
print(min(a))#minimum
print(sum(a))#sum

list comprehension:
It is a short and efficient way to create a new list from an existing iterable(list,tuple,string,range,etc)

1:Normal 
squares=[i**2 for i in range(1,6)]
print(squares)

2:with condition
even=[i for i in range(1,11) if i%2==0]
print(even)

3:With conditon if..else
res=['even' if i%2==0 else 'Odd' for i in range(1,6)]
print(res)

'''