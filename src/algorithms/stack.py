class Stack:
    def __init__(self):
        self._items = []

    def push(self, item):
        self._items.append(item)

    def pop(self):
        if self._items:
            return self._items.pop(-1)
        else:
            raise IndexError("Stack is empty")

    def peek(self):
        if self._items:
            return self._items[-1]
        else:
            raise IndexError("Stack is empty")

    def __len__(self):
        return len(self._items)

    def __bool__(self):
        return bool(self._items)