print("  Replace one element in a tuple by converting it into a list. ")


t1=(1,2,3,4,5,6,7,8,9,10)
print(type(t1))
print(t1)
print("tuple to list")

list1=list(t1)
print(type(list1))
print("replacing value in the list")
list1[4]=55
print(list1)

print("tuple to list")
tuple1=tuple(list1)
print(type(tuple1))
print(tuple1)



