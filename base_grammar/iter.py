# 迭代器

list=[1,2,3,4]

_iter = iter(list)

# i = next(_iter)
# print(i)

# i = next(_iter)
# print(i)

# i = next(_iter)
# print(i)

# i = next(_iter)
# print(i)

# # StopIteration
# i = next(_iter)
# print(i)

for i in _iter:
    print(i,end="__")


print("=======================")

_iter2 = iter(list)

while True:
    try:
        print(next(_iter2))
    except StopIteration:
        break


print("=======================")


# 把一个类作为一个迭代器使用需要在类中实现两个方法 __iter__() 与 __next__() 。

class MyNumbers:
  def __iter__(self):
    self.a = 0
    return self
 
  def __next__(self):
    if self.a <= 10:
        x = self.a
        self.a += 1
        print("next->")
        return x
    else:
       raise StopIteration
  
myclass = MyNumbers()
myiter = iter(myclass)
 
while True:
   try:
      print(next(myiter))
   except StopIteration:
      break

print("=================")

myclass2 = MyNumbers()
myiter2 = iter(myclass2)

for i in myiter2:
   print(i)


