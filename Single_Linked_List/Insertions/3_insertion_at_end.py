class node:
    def __init__(self,data,next = None):
        self.data = data
        self.next = next

first = node(10)
second = node(20) 
third = node(30)

first.next = second
second.next = third

new = node(40)

current = first
while current.next:
    current = current.next
current.next = new


current = first
while current:
    print(current.data, end=" -> ")
    current = current.next