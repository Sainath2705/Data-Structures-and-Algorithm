from array import *

#To store integer numbers
a = array('i', [1, 2, 3, 4, 5])

#simple for loop
for i in range(0, len(a)):
    print(a[i], end = ' ')
print()

#enhanced for loop
for x in a:
    print(x, end = " ")
print()

b = array('f', [1, 2, 3, 4.451541, 5.32])
#simple for loop
for i in range(0, len(a)):
    print(round(b[i],3), end = ' ')
print()

#enhanced for loop
for x in b:
    print(round(x,2), end = " ")
print()
