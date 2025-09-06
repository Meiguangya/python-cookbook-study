## 问题 

# 如果一个可迭代对象的元素个数超过变量个数时，会抛出一个 ValueError 。 那么怎样才能从这个可迭代对象中解压出 N 个元素出来？

def average(numbers):
    """计算一个数字列表的平均值"""
    if len(numbers) == 0:
        return 0  # 或者返回 None, 或者抛出异常
    return sum(numbers) / len(numbers)

def drop_first_last(grades):
    first,*middle,last = grades
    return average(middle)

grades = [98,22,33,50,80]
print(drop_first_last(grades))



*trailing, current = [10]

print(trailing)
print(current)


# 扩展的迭代解压语法是专门为解压不确定个数或任意个数元素的可迭代对象而设计的。 
# 通常，这些可迭代对象的元素结构有确定的规则（比如第 1 个元素后面都是电话号码）， 
# 星号表达式让开发人员可以很容易的利用这些规则来解压出元素来。 而不是通过一些比较复杂的手段去获取这些关联的元素值。

# 星号表达式在迭代元素为可变长元组的序列时是很有用的。 比如，下面是一个带有标签的元组序列：

records = [
    ('foo', 1, 2),
    ('bar', 'hello'),
    ('foo', 3, 4),
]
def do_foo(x, y):
    print('foo', x, y)

def do_bar(s):
    print('bar', s)


for tag, *args in records:
    if tag == 'foo':
        do_foo(*args)
    elif tag == 'bar':
        do_bar(*args)



# 星号解压语法在字符串操作的时候也会很有用，比如字符串的分割。
line = 'nobody:*:-2:-2:Unprivileged User:/var/empty:/usr/bin/false'

uname, *fields, homedir, sh = line.split(':')

print(f"fields={fields}")



record = ('ACME', 50, 123.45, (12, 18, 2012))
name, *_, (*_, year) = record
