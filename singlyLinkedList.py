class Node:
    def __init__(self,data,next=None):
        self.data=data
        self.next=next

class Singularll:
    def __init__(self,head=None):
        self.head=head

    def insertAtEnd(self, value):
        temp=Node(value)

        if(self.head!=None):
            t1=self.head
            while(t1.next != None):
                t1 = t1.next
            t1.next = temp
        else:
            self.head=temp


    def insertionAtBeg(self,value):
        temp=Node(value)
        temp.next=self.head
        self.head=temp


    def insertInMiddle(self,value,x):
        temp=Node(value)
        t1=self.head
        while(t1.next != None):
            if(t1.data==x):
                temp.next=t1.next
                t1.next=temp
            t1 = t1.next

    def deletell(self,value):
        t1 = self.head
        prev = t1
        if(t1.data == value):
            self.head=t1.next
        while(t1.next != None):
            if(t1.data == value):
                prev.next = t1.next
                break
            else:
                prev = t1
                t1 = t1.next
            if(t1.data == value):
                prev.next=None


    def printll(self):
        t1=self.head
        while(t1.next != None):
            print(t1.data, end=" --> ")
            t1 = t1.next
        print(t1.data)

obj = Singularll()
obj.insertionAtBeg(10)
obj.insertionAtBeg(20)
obj.insertionAtBeg(30)
obj.insertionAtBeg(40)
obj.insertAtEnd(5)
obj.insertInMiddle(25,30)
obj.printll()
obj.deletell(25)
obj.printll()