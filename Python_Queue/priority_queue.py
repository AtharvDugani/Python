class Node:
    def __init__(self, data, pr):
        self.data = data
        self.pr =pr
        self.next = None
class pq:
    def __init__(self):
        self.front = self.rear = None

    def isempty(self):
        return self.front is None
    
    def enqueue(self, data, pr):
        new_node = Node(data, pr)
        if self.isempty():
            self.front = self.rear = new_node
            return
        elif self.front.pr > new_node.pr:
            new_node.next = self.front
            self.front = new_node
            return
        else:
            curr = self.front
            while curr.next is not None and curr.next.pr <= new_node.pr:
                curr = curr.next
            new_node.next = curr.next
            curr.next = new_node
            if new_node.next is None: # if the Priority is Greater all other priorirty in the queue
                self.rear = new_node

    def dequeue(self):
        curr = self.front
        print("Dequeued: ", curr.data)
        self.front = self.front.next

    def printqueue(self):
        curr = self.front
        while curr:
            print(curr.data,end=" ")
            curr =curr.next
        print()

q = pq()

q.enqueue(1, 5)
q.enqueue(10, 1)
q.enqueue(20, 3)
q.enqueue(5, 4)
q.enqueue(50, 8)

q.printqueue()

q.dequeue()

q.printqueue()
