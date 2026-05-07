from array import *

val = array('i',[])
n = int(input("enter a number:"))
for i in range(0,n):
    val.append(int(input(f"enter a input for {i}th place:")))

for x in val:
    print(x,end = " ")