"""Task 1: dynamic-array operations and a singly linked list."""


class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class SinglyLinkedList:
    def __init__(self):
        self.head = None
        self.tail = None

    def append(self, value):
        node = Node(value)
        if self.head is None:
            self.head = self.tail = node
        else:
            self.tail.next = node
            self.tail = node

    def insert_after(self, target, value):
        current = self.head
        while current is not None:
            if current.data == target:
                node = Node(value)
                node.next = current.next
                current.next = node
                if current is self.tail:
                    self.tail = node
                return True
            current = current.next
        return False

    def to_list(self):
        result = []
        current = self.head
        while current is not None:
            result.append(current.data)
            current = current.next
        return result


def run_checks():
    labels = ["A", "B", "C", "D"]
    labels.insert(1, "X")
    assert labels == ["A", "X", "B", "C", "D"]
    labels.pop(3)
    assert labels == ["A", "X", "B", "D"]
    labels.append("E")
    assert labels == ["A", "X", "B", "D", "E"]

    linked = SinglyLinkedList()
    for value in ("A", "B", "C"):
        linked.append(value)
    assert linked.insert_after("B", "X") is True
    assert linked.to_list() == ["A", "B", "X", "C"]
    assert linked.insert_after("Z", "Y") is False
    assert linked.to_list() == ["A", "B", "X", "C"]

    empty = SinglyLinkedList()
    empty.append("A")
    assert empty.head is empty.tail


if __name__ == "__main__":
    run_checks()
    values = ["A", "B", "C", "D"]
    print("Бастапқы массив:", values)
    values.insert(1, "X")
    print("insert(1, X):", values)
    values.pop(3)
    print("pop(3):", values)
    values.append("E")
    print("append(E):", values)

    linked = SinglyLinkedList()
    for value in ("A", "B", "C"):
        linked.append(value)
    print("B-дан кейін X қосылды:", linked.insert_after("B", "X"))
    print("Байланысқан тізім:", linked.to_list())
    print("Тексерулер өтті.")
