
# 问题 怎样从一个集合中获得最大或者最小的 N 个元素列表？

import heapq

nums = [1, 8, 2, 23, 7, -4, 18, 23, 42, 37, 2]

# [42, 37, 23]
print(heapq.nlargest(3, nums))

# [-4, 1, 2]
print(heapq.nsmallest(3, nums))


# 两个函数都能接受一个关键字参数，用于更复杂的数据结构中：

portfolio = [
    {'name': 'IBM', 'shares': 100, 'price': 91.1},
    {'name': 'AAPL', 'shares': 50, 'price': 543.22},
    {'name': 'FB', 'shares': 200, 'price': 21.09},
    {'name': 'HPQ', 'shares': 35, 'price': 31.75},
    {'name': 'YHOO', 'shares': 45, 'price': 16.35},
    {'name': 'ACME', 'shares': 75, 'price': 115.65}
]

# lambda匿名函数
cheap = heapq.nsmallest(3, portfolio, key=lambda s: s['price'])


# 定义一个普通函数，它接收一个字典 s，返回其 'price' 值
def get_price(s):
    return s['price']

expensive = heapq.nlargest(3, portfolio, key=get_price)


# 如果你想在一个集合中查找最小或最大的 N 个元素，并且 N 小于集合元素数量，
# 那么这些函数提供了很好的性能。 
# 因为在底层实现里面，首先会先将集合数据进行堆排序后放入一个列表中：

nums = [1, 8, 2, 23, 7, -4, 18, 23, 42, 37, 2]

heap = list(nums)
heapq.heapify(heap)

# 最小堆
print(heap)


r = heapq.heappop(heap)

print(r)

r = heapq.heappop(heap)
print(r)