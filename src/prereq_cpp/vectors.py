def copied(a):
    a = a.copy()
    a[0] = 9
def changed(a):
    a[0] = 9
a = [3, 7]
copied(a)
print(a[0])
changed(a)
print(a[0])
print(sum(a))
