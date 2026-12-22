a = [2, 5, 8]
print(a[2])
try:
    print(a[3])
except IndexError:
    print("index out of range")
