def balanced_parentheses(text):
    stack = Stack()

    for char in text:
        if char == "(":
            stack.push(char)
        elif char == ")":
            if stack.is_empty():
                return False
            stack.pop()

    return stack.is_empty()