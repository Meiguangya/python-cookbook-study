def my_decorator(func):
    def wrapper():
        print("在原函数之前执行")
        func()
        print("在原函数之后执行")
    return wrapper

@my_decorator
def say_hello():
    print("Hello!")

say_hello()

print("=========================")

def decorator_function(original_function):
    def wrapper(*args, **kwargs):
        # 这里是在调用原始函数前添加的新功能
        print(f"args:{args}")
        print(f"kwargs:{kwargs}")
        
        result = original_function(*args, **kwargs)
        
        # 这里是在调用原始函数后添加的新功能
        print("-over-")
        
        return result
    return wrapper

# 使用装饰器
@decorator_function
def greet(name, message="Hello", punctuation="!"):
    return f"{message}, {name}{punctuation}"

# 测试不同调用方式
print(greet("Alice")) 

print("=========================")

print(greet("Bob", message="Hi")) 

print("=========================")

print(greet("Charlie", "Hey", punctuation="!!!")) 

print("=========================")


def process_data(*args,**kwargs):
    print(f"{args}")
    for key, value in kwargs.items():
        print(f"{key}: {value}")

process_data("韩立",456,name="Alice", age=30, city="New York")