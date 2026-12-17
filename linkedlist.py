class Node:
    def __init__(self,data):
        self.data = data
        self.next = None


n1 = Node(100)
n2 = Node(200)
n3 = Node(300)
n4 = Node(400)

n1.next = n2
n2.next = n3
n3.next = n4

head = n1
current = head

while current != None :
    print(current.data)
    current = current.next
