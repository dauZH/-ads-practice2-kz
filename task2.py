class Stack:
    def __init__(self):
        self._items = []

    def push(self, x): self._items.append(x)
    def pop(self): return self._items.pop()
    def peek(self): return self._items[-1]
    def is_empty(self): return not self._items
    def size(self): return len(self._items)

def balanced_parentheses(text):
    stack = Stack()
    for ch in text:
        if ch == "(":
            stack.push(ch)
        elif ch == ")":
            if stack.is_empty():
                return False
            stack.pop()
    return stack.is_empty()