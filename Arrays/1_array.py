import array as arr
a = arr.array('i', [1, 2, 3, 4, 5])
#simple for
for i in range(0, len(a)):
    print(a[i], end = ' ')
print()

#enhanced for loop
for x in a:
    print(x, end = " ")

print()
#To print the typecode
print(f"This the the Typecode : '{a.typecode}'")

#To reverse the array
a.reverse()
print("Reversed array in below:")
for x in a:
    print(x, end = ",")

print()
#To add an element in an array
a.insert(5,50)       #To insert
a.append(100)        #To append
a.pop(1)             #To pop
a.pop()              #Pops last element
a.remove(5)          #To remove particular number
a[5] = 55            #To override

print("added 50 on index 5:")
for y in a:
    print(y, end = " ")