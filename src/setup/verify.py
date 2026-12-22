import sys
import notebook
import matplotlib
import jupyterquiz
import jupytercards

print("Python", sys.version.split()[0])
assert sys.version_info >= (3, 10)
print("Imports OK")

a = [5, 2, 4, 2]
for i in range(1, len(a)):
    key = a[i]
    j = i - 1
    while j >= 0 and a[j] > key:
        a[j + 1] = a[j]
        j -= 1
    a[j + 1] = key

assert a == [2, 2, 4, 5]
print(a)
print("Verification OK")
