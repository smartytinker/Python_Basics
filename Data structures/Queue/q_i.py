"""
double ended queue
both enque and deque will have O(1) tc
"""
from collections import deque
q = deque()
q.append("Arya")
q.append("Priya")
q.append("You")
q.append("Friya")
print(q)
q.popleft()
print(q)
q.pop()
print(q)