class Node:
    def __init__(self, value):
        self.value = value
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None

#Sona eleman ekleme: Append
    def append(self, value):
        new_node = Node(value)
        # Boş liste kontrolü
        if self.head == None:
            self.head = new_node
            return # This return stops the function if this sequence happens
        # Dolu liste
        current = self.head
        while current.next is not None:
            current = current.next
        current.next = new_node

    # Başa eleman ekleme
    def prepend(self, value):
        new_node = Node(value)
        new_node.next = self.head
        self.head = new_node

    # Eleman silme
    def delete(self, value):
        
        # Boş liste
        if self.head == None:
            return
        
        # Baştaki elemanı silme
        elif self.head.value == value:
            self.head = self.head.next
            return

        # Ortadan veya sondan eleman silme
        current = self.head
        while current.next is not None:
            if current.next.value == value:
                current.next = current.next.next
                return
            current = current.next

        # Calling String
    def __str__(self):
        parts = []
        current = self.head
        while current is not None:
            parts.append(str(current.value))
            current = current.next
        return " -> ".join(parts) + " -> None"

    def __len__(self):
        len = 0
        current = self.head
        while current:
            len += 1
            current = current.next
        return len

    def reverse(self):
        pre = None
        now = self.head
        
    # eleman yoksa veya 1 eleman varsa döngü başlamaz    
        while now:
            post = now.next
            now.next = pre
            pre = now
            now = post  
        self.head = pre
        
        
            


empty = LinkedList()
print(empty)
empty.reverse()
print(empty)

single = LinkedList()
single.append(1)
single.reverse()
print(single)
