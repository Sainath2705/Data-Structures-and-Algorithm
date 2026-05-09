class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


# Create linked list: 10 → 20 → 30 → 40
first = Node(10)
second = Node(20)
third = Node(30)
fourth = Node(40)

first.next = second
second.next = third
third.next = fourth


# Delete first node
first = first.next


# Traverse and print
current = first
while current:
    print(current.data, end=" -> ")
    current = current.next

print("None")