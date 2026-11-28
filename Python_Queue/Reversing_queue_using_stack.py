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
   
    def dequeue(self):
        if self.isempty():
            print("Queue is empty")
            return None

        dequeued_element = self.front.data
        self.front = self.front.next

        # If queue becomes empty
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

def reverse_queue(q):
    print("Reverse queue using Stack: ")
    s = stack()
    while not q.isempty():
        s.push(q.dequeue())
    while not s.isempty():
        q.enqueue(s.pop())
    print("Queue is Reversed")
    q.printqueue()


q = queue()
print("Initial queue: ")
q.enqueue(1)
q.enqueue(2)
q.enqueue(3)
q.enqueue(4)
q.enqueue(5)
q.printqueue()
reverse_queue(q)



