class node:
    def __init__(self,data,next=None):
        self.data = data
        self.next = next

first = node(10)
second = node(20,first)
third = node(30,second)
fourth = node(40,third)

current = fourth
while current:
    print(current.data)
    current = current.next


print()


class node:
    def __init__(self,data):
        self.data = data
        self.next = None    

first = node(10)
second = node(20)
third = node(30)
fourth = node(40)

first.next = second
second.next = third
third.next = fourth

current = first
while current:
    print(current.data)
    current = current.next