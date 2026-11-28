class Node:
    def __init__(self,data):
        self.data = data
        self.next = None
class stack:
    def __init__(self):
        self.top = None
    def isempty(self):
        return self.top is None
    def push(self, data):
        new_node = Node(data)
        new_node.next = self.top
        self.top = new_node
    def pop(self):
        if self.isempty():
            print("Stack is empty")
            return None
        poped_element = self.top.data
        self.top = self.top.next
        return poped_element
    def printstack(self):
        curr = self.top
        while curr:
            print(curr.data)
            curr = curr.next
class queue:
    def __init__(self):
        self.front = self.rear = None
    def isempty(self):
        return self.front is None
    def enqueue(self, data):
        new_node = Node(data)
        if self.rear is None:
            self.front = self.rear = new_node
        else:
            self.rear.next = new_node
            self.rear = new_node
    def dequeue (self):
        if self.isempty():
            print("Queue is Empty")
            return
        dequeued_element = self.front.data
        self.front = self.front.next

        if self.front is None:
            self.rear = None
        return dequeued_element
    
    def printqueue(self):
        curr = self.front
        if self.isempty():
            print("Empty Queue")
        while curr != None:
            print(curr.data, end=" ")
            curr = curr.next
        print()

def reverse_stack(s):
    print("Reverse stack using Queue: ")
    q = queue()
    while not s.isempty():
        q.enqueue(s.pop())
    while not q.isempty():
        s.push(q.dequeue())
    print("Stack is reveresed: ")
    s.printstack()

s = stack()
print("Initial stack: ")
s.push(10)
s.push(20)
s.push(30)
s.push(40)
s.push(50)
s.printstack()
reverse_stack(s)





