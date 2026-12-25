# 1.1 Динамикалық массив
a = [10, 20, 30, 40]
a.insert(2, 25)
print(a)
a.pop(3)
print(a)
a.append(50)
print(a)


# 1.2 Бір бағытты байланысқан тізім
class Node:
    def __init__(self, data):
        self.data, self.next = data, None

class SinglyLinkedList:
    def __init__(self):
        self.head = self.tail = None

    def append(self, value):
        node = Node(value)
        if self.tail:
            self.tail.next = node
        else:
            self.head = node
        self.tail = node

    def insert_after(self, target, value):
        cur = self.head
        while cur:
            if cur.data == target:
                node = Node(value)
                node.next, cur.next = cur.next, node
                if cur == self.tail:
                    self.tail = node
                return True
            cur = cur.next
        return False

    def to_list(self):
        result, cur = [], self.head
        while cur:
            result.append(cur.data)
            cur = cur.next
        return result