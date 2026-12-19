from collections import deque

queue = deque(["Eric", "John", "Michael"])

queue.append("Terry")
queue.append("Graham")

queue.popleft()
queue.popleft()

print(queue)

a = "Hello, World!"
print(a.upper())

gigione = "gigione"
print(gigione.upper())
