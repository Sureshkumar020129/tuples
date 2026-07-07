print("  Sort a tuple in descending order")

t1=(1,5,2,9,10,4,3,7,8)
t2=(sorted(t1))
t3=tuple(reversed(t2))
print(t3)
print(type(t3))