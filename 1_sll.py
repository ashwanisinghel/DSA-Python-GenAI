#singly list 
"""
list - list is linear collection of data items also known as list item
example list of marks [30,39,40], list of city names [mau, varansi, ahmdebad, chennai]

A linked list is just a chain of nodes where each node knows about the next one. 

"""

class Node:
    def __init__(self,item = None, next = None):

        self.item = item
        self.next = next

class SLL:
    def __init__(self):
        self.head = None
        self.size = 0
    
    def insertAtBegining(self,data):
        newNode = Node(data)
        newNode.next = self.head
        self.head = newNode
        self.size+=1
    def insertAtEnd(self,data):
        newNode = Node(data)
        if not self.head:
            self.head = newNode
            self.size+=1


myList = SLL()
myList.insertAtBegining(3)
print(myList.head.item)
myList.insertAtBegining(5)
print(myList.head.next)
print(myList.head.next.item)