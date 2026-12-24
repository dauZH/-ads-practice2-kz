"""Task 2: stack implementation and balanced-parentheses checking."""


class Stack:
    def __init__(self):
        self._items = []

    def push(self, value):
        self._items.append(value)

    def pop(self):
        if self.is_empty():
            raise IndexError("pop from empty stack")
        return self._items.pop()

    def peek(self):
        if self.is_empty():
            raise IndexError("peek from empty stack")
        return self._items[-1]

    def is_empty(self):
        return len(self._items) == 0

    def size(self):
        return len(self._items)


def balanced_parentheses(text):
    """Check round parentheses; other characters are ignored."""
    stack = Stack()
    for char in text:
        if char == "(":
            stack.push(char)
        elif char == ")":
            if stack.is_empty():
                return False
            stack.pop()
    return stack.is_empty()


def run_checks():
    stack = Stack()
    assert stack.is_empty() and stack.size() == 0
    stack.push("A")
    stack.push("B")
    assert stack.peek() == "B"
    assert stack.pop() == "B"
    assert stack.pop() == "A"
    assert stack.is_empty()

    for operation in (stack.pop, stack.peek):
        try:
            operation()
        except IndexError:
            pass
        else:
            raise AssertionError("Empty stack operation should raise IndexError")

    cases = {
        "(a + b)": True,
        "((a + b)": False,
        "a + b)": False,
        "(()())": True,
        "(x)()": True,
        "": True,
    }
    for text, expected in cases.items():
        assert balanced_parentheses(text) is expected


if __name__ == "__main__":
    run_checks()
    stack = Stack()
    stack.push("A")
    stack.push("B")
    print("push(A), push(B), peek():", stack.peek(), "стек:", stack._items)
    print("pop():", stack.pop(), "стек:", stack._items)
    stack.push("C")
    print("push(C), стек:", stack._items)

    for text in ("(a + b)", "((a + b)", "a + b)", "(()())"):
        print(f"{text!r}: {balanced_parentheses(text)}")
    print("Тексерулер өтті.")
