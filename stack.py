class Stack:
    def __init__(self):
        self.items = []

    def push(self, item):
        self.items.append(item)

    def is_empty(self):
        return len(self.items) == 0

    def pop(self):
        if not self.is_empty():
            return self.items.pop()
        return "Stack is Empty"

    def display(self):
        print(self.items)


s = Stack()

s.push(1)
s.push(2)
s.push(3)

print("Popped:", s.pop())

s.display()