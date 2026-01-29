
class Stack:
    def __init__(self):
        self.items = []

    def is_empty(self):
        if len(self.items) == 0:
            return True
        else:
            return False

    def push(self, item):
        self.items.append(item)
        return None

    def pop(self):
        try:
            self.items.pop(-1)
            if self.is_empty():
                return None
            else:
                return self.items[-1]
        except IndexError:
            print ("Exception: can't pop empty stack")

    def peek(self):
        try:
            return self.items[-1]
        except IndexError:
            print ("Exception: can't peek empty stack")

    def size(self):
        return len(self.items)



