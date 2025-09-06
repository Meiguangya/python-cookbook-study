from functools import reduce

numbers = [1, 2, 3, 4, 5]


r = map(lambda i : i*2,numbers)

print(type(r))

print(r)

l = list(r)

# [2, 4, 6, 8, 10]
print(l)

l2 = list(filter(lambda x : x % 3 == 0,l))

# [6]
print(l2)


ss = reduce(lambda x,y:x +" "+ y,["the","apple","is","red"])
print(ss)