class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

# Create list
first = Node(10)
second = Node(20)
third = Node(30)

first.next = second
second.next = third

# Reverse linked list
prev = None
current = first

while current:
    next_node = current.next
    current.next = prev
    prev = current
    current = next_node

first = prev

# Print reversed list
current = first
while current:
    print(current.data, end=" -> ")
    current = current.next

print("None")