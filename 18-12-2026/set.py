set={10,20,30,40}
set.add(50)
print(set)

set={10,20,30,40}
set.discard(20)
print(set)

a={10,20,30}
b={30,40,50}
print(a.intersection(b))


a={10,20,30,40}
b={30,40,50}
print(b.intersection(a))



a={10,20,30}
b={30,40,50}
print(a.union(b))


a={10,20,30}
b={30,40,50}
print(a.difference(b))


a={10,20,30}
b={30,40,50}
print(b.difference(a))


a={10,20,30}
b={30,40,50}
print(a.symmetric_difference(b))



a={10,20,30,40}
b={30,40,50}
print(b.symmetric_difference(a))


set={10,20,30}
set.update({40,50,60})
print(set)


set={10,20,30,40}
set.remove(30)
print(set)


set={10,20,30,40}
set.copy()
print(set)


set={10,20,30,40}
set.clear()
print(set)

