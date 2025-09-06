# 在迭代操作或者其他操作的时候，怎样只保留最后有限几个元素的历史记录？


from collections import deque

import os

# 获取当前脚本文件的目录
script_dir = os.path.dirname(os.path.abspath(__file__))

print(script_dir)

# 基于脚本目录构建目标文件的路径
file_path = os.path.join(script_dir, '..', 'cookbook', 'simple.txt')

# 现在使用这个绝对路径或修正后的相对路径
print(f"尝试打开文件: {file_path}") # 调试用，看看路径对不对

def search(lines, pattern, history=5):
    previous_lines = deque(maxlen=history)
    for line in lines:
        if pattern in line:
            yield line, previous_lines
        previous_lines.append(line)

# Example use on a file
# if __name__ == '__main__':
#     with open(file_path) as f:
#         for line, prevlines in search(f, 'Python', 5):
#             for pline in prevlines:
#                 print(pline, end='')
#             print(line, end='')
#             print('-' * 20)

q = deque(maxlen=3)
q.append(1)
q.append(2)
q.append(3)
print(q)

q.append(4)
q.append(5)
print(q)


# 更一般的， deque 类可以被用在任何你只需要一个简单队列数据结构的场合。 
# 如果你不设置最大队列大小，那么就会得到一个无限大小队列，你可以在队列的两端执行添加和弹出元素的操作。
q = deque()
q.append(1)
q.append(2)
q.append(3)

q.appendleft(4)

q.pop()


q.popleft()
