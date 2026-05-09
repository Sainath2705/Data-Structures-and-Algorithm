class node:
    def __init__(self,data,next=None):
        self.data = data
        self.next = next

first = node(10)
second = node(20) 
third = node(30)

first.next = second
second.next = third
print("This is insertion at the beginning")
#insertion at beginning
beg = node(5)
beg.next = first
first = beg 

current = first
while current:
    print(current.data)
    current = current.next

print("This is insertion at the end")
#insertion at end
end = node(40)
current = first
while current.next:
    current = current.next
current.next = end

current = first
while current:
    print(current.data)
    current = current.next

print("This is insertion in the middle")
#insertion in middle
pos = 3
mid = node(25)
current = first
count = 1
while count < pos -1 :
    current = current.next
    count+= 1
mid.next = current.next
current.next = mid

current = first
while current:
    print(current.data)
    current = current.next