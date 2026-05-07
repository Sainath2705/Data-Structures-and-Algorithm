from array import *

val = array('i',[1,2,3,4,5,6,7])
print("This is original array:")
for x in val:
    print(x,end = " ")
print()


print("This is copy of array:")
copyarray = array(val.typecode,(x for x in val))
for x in copyarray:
    print(x, end = " ")


#This is the squarring of the copied array
print("This is copy of array:")
copyarray = array(val.typecode,(x*2 for x in val))
for x in copyarray:
    print(x, end = " ")