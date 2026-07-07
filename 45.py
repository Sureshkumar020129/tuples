print("  Count how many even and odd numbers are present in a tuple.")

t1=(1,2,3,4,5,6,7,8,9,10)
even=0
odd=0
for i in t1:
   if i%2==0:
    even=even+1
   else:
    odd=odd+1
print(even) 
print(odd)       