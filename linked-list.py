class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

node1 = Node('Buksan mo by Willie Revillame')
head = node1

def insertNodeAtTheBeginning(data):
    global head
    newNode = Node(data)

    if(head == None):
        head = newNode
    else:
        newNode.next = head
        head = newNode

def insertNodeAtTheEnd(data):
    global head
    newNode = Node(data)

    if(head == None):
        head = newNode
    else:
        current = head
        while(current.next != None):
            current = current.next
        current.next = newNode

def insertNodeAfterGivenNode(data, node):
    global head
    newNode = Node(data)

    if(head == None):
        head = newNode
    else:
        current = head.next
        prev = head

        while(prev.data != node):
            prev = current
            current = current.next

            if(current == None):
                print('The node does not exist')
                return

    newNode.next = current
    prev.next = newNode

def traverseLinkedList():
    current = head
    while(current):
        print(current.data, end=" -> ")
        current = current.next


insertNodeAtTheBeginning('Ale by The Bloomfields')

insertNodeAtTheBeginning('Line Without a Hook')

insertNodeAtTheBeginning('Blue by young kai')

insertNodeAtTheEnd('Racing into the Night')

insertNodeAtTheEnd('Night Dancer')

insertNodeAfterGivenNode('Mr loverman', 'Line Without a Hook')

insertNodeAfterGivenNode('Pasilyo', 'Buksan mo by Willie Revillame')

traverseLinkedList()