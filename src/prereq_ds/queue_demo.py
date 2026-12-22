from collections import deque

stack = [4, 7, 9]
queue = deque(stack)
print("stack:", stack.pop(), stack.pop(), stack.pop())
print("queue:", queue.popleft(), queue.popleft(), queue.popleft())
