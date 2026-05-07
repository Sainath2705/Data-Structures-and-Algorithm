from array import *
val = array('i', [1, 2, 3, 4, 5])

# a = val[1:3]
# b = val[:3]
# c = val[3:]
a = val[::-1]    #reversing using slicing
for x in a:
    print(x, end = ' ')
print()