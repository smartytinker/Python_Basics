#1. What is a stack?
#2. undo, reverse, backtrack, matching, previous
#3. list is basically stack - append(), pop() 

stack = []
stack.append("a")
stack.append("b")
stack.append("c")
print(stack)
stack.pop()
print(stack)
print(len(stack) == 0)
