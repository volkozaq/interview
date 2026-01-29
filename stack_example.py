from stack import Stack


stack = Stack()
print(stack.is_empty())
stack.pop()
stack.peek()
stack.push(12)
stack.push(8)
stack.push(5)
stack.push(9)
stack.push(1)
stack.push(2)
stack.push(3)
stack.push(4)

print(stack.is_empty())

print(stack.size())
print(stack.peek())

stack.pop()

print(stack.size())
print(stack.peek())