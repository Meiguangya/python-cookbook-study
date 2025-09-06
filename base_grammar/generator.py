# 在 Python 中，使用了 yield 的函数被称为生成器（generator）。


def say_word(word:str):
    for i in word:
        yield i


g = say_word('hello')

i = next(g)
print(i)

i = next(g)
print(i)

print("======================")

def fibonacci(n):
    a,b,count = 0,1,0
    while True:
        if(count > n):
            return
        yield a
        a,b = b,a+b
        count +=1

f = fibonacci(10)

while True:
   try:
      print(next(f),end="--")
   except StopIteration:
       break

