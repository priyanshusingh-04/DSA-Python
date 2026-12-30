class Node:
    def __init__(self,value = None):
        self.prev=None
        self.data=value
        self.next=None

class doublyLL:
    def __init__(self):
        self.head=None

    def insertionaAtEnd(self,value):
        temp = Node(value)

        if(self.head == None): #If the doubly liked list is enpty
            self.head = temp
            return

        t = self.head
        while(t.next != None):
            t=t.next
        t.next = temp
        temp.prev = t

    def insertionAtBeg(self, value):
        temp = Node(value)

        if(self.head == None):
            self.head = temp
            return

        temp.next = self.head
        self.head.prev = temp
        self.head = temp

    #def insertionInMiddle(self, value,x):
    #    temp = Node(value)
    #    t = self.head
#
    #    while(t != None):
    #        if(t.data == x):
    #            break
    #        else:
    #            t=t.next
#
    #    if(t == None):
    #        print("Target value not found")
    #        return
#
    #    temp.next = t.next
    #    temp.prev = t
#
    #    if(t.next != None):
    #        t.next.prev = temp
#
    #    t.next = temp

    def insertInMid(self,value,x):
        temp = Node(value)
        t = self.head
        while(t.next != None):
            if(t.data == x):
                break
            else:
                t=t.next

        temp.next = t.next
        t.next.prev=temp
        t.next = temp
        temp.prev = t




    def deletionDLL(self,value):
        if(self.head == None):
            print("Doubly Linked list is empty")

        t = self.head
        if(t.data == value):
            self.head = t.next
            self.head.prev = None
            return

        while(t.next != None):
            if(t.data == value):
                t.prev.next = t.next
                t.next.prev = t.prev
                return
            else:
                t=t.next

        if(t.data == value):
            t.prev.next = None


    def printDLL(self):
        t=self.head
        while(t.next != None):
            print(t.data, end=" <--> ")
            t=t.next
        print(t.data)

obj = doublyLL()
obj.insertionaAtEnd(10)
obj.insertionaAtEnd(20)
obj.insertionaAtEnd(30)
obj.insertionaAtEnd(40)
obj.insertionAtBeg(5)
#obj.insertionInMiddle(50,30)
obj.insertInMid(50,30)
obj.printDLL()
obj.deletionDLL(5)
obj.deletionDLL(30)
obj.deletionDLL(40)
obj.printDLL()
            
