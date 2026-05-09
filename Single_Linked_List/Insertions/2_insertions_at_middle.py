class node:
    def __init__(self,data,next = None):
        self.data = data
        self.next = next

first = node(10)
second = node(20) 
third = node(30)

first.next = second
second.next = third

pos = 3
new = node(25)
current = first
count = 1
while count < pos - 1:
    current = current.next
    count += 1
new.next = current.next
current.next = new

current = first
while current:
    print(current.data, end=" -> ")
    current = current.next