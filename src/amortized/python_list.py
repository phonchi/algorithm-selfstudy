# Observation only: when does this CPython's list grow its pointer array?
import sys

print("Python", sys.version.split()[0])
items = []
size = sys.getsizeof(items)
print("length  bytes  slots")
for i in range(1, 81):
    items.append(i)
    current = sys.getsizeof(items)
    if current != size:              # a larger block was allocated
        slots = (current - sys.getsizeof([])) // 8
        print(f"{i:6} {current:6} {slots:6}")
        size = current
