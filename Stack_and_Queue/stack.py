stack=[]

stack.append("a")
stack.append("b")
stack.append("c")
stack.append("d")
print(stack)

#returning top item 
print(stack[-1])
stack.pop()  # automatical remove top element or last element
print(stack)

print(len(stack)==0)
print(stack.peek())