print("  Remove an element from a tuple by converting it into a list. ")

t1=(1,2,3,4,5,6,7,8,9,10)
list1=list(t1)
print(type(list1))
print(type(t1))
print("before remove element ")
print(list1)

list1.remove(5)
tuple1=tuple(list1)
print(type(tuple1))
print("after removing element")
print(tuple1)