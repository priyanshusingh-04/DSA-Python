class Node:
    def __init__(self, data, next=None):
        self.data=data
        self.next=next

class singlyCircularLL:
    def __init__(self, head=None):
        self.head=head

    def insertionAtEnd(self, value):
        temp = Node(value)
        if(self.head != None):
            t=self.head
            while(t.next != self.head):
                t=t.next
            t.next =temp
            temp.next = self.head
        else:
            self.head=temp
            temp.next=self.head

    def insertAtBeg(self, value):
         temp=Node(value)

         if(self.head != None):
                t=self.head
                temp.next=t
                
                while(t.next != self.head):
                    t=t.next
                t.next = temp
                self.head=temp
         else:
            self.head = temp
            temp.next=self.head
    def insertAtMid(self, value, x):
        temp=Node(value)
        t=self.head

        if(self.head != None):
            while(t.next != self.head):
                if(t.data == x):
                    break
                t=t.next

            if(t.data == x):
                temp.next = t.next
                t.next = temp
            else:
                print("Value not found")
        else:
            print("Linked list is empty")
           
    def deleteLL(self, value):
        t=self.head
        prev = t
        if(t != None):
            if(t.data == value):
                if(t.next == self.head):
                    self.head=None
                    return
                self.head = t.next
                while(t.next != self.head):
                    t=t.next
                t.next=self.head
                return
            
            while(t.next != self.head):
                if(t.data == value): 
                    prev.next=t.next
                    return
                else:
                    prev=t
                    t=t.next
            if(t.data == value):
                prev.next = t.next
            else:
                print("Value not found")
        else:
            print("Linked List is empty")
            

        

        

    
    def printLL(self):
        t=self.head

        if(t == None):
            print("Linked list is empty")
            return
        
        while(t.next != self.head):
            print(t.data, end=" --> ")
            t=t.next
        print(t.data)

    def checkCircular(self):
        t=self.head

        if(t == None):
            print("Linked List is empty")
            return

        while(t.next != None and t.next != self.head):
            t=t.next

        if(t.next == self.head):
            print("Yes, it is a Circular Linked List")
        else:
            print("No, it is not a Circular Linked List")

obj=singlyCircularLL()
obj.insertionAtEnd(10)
obj.insertionAtEnd(20)
obj.insertionAtEnd(30)
obj.insertAtBeg(5)
obj.insertAtMid(40,30)
obj.deleteLL(40)
obj.printLL()
obj.checkCircular()


