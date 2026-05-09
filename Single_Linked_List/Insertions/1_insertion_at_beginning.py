class node:
    def __init__(self,data,next = None):
        self.data = data
        self.next = next

first = node(10)
second = node(20) 
third = node(30)

first.next = second
second.next = third

new = node(5)
new.next = first
first = new

current = first
while current:
    print(current.data, end=" -> ")
    current = current.next