import time
from functools import wraps

""" def outer_function(msg):
    def inner_function():
        print(f"消息是: {msg}")
    return inner_function

my_func = outer_function("Hello World")
my_func()

print("\n"+"="*50)

def timer(func):
    @wraps(func)
    def wrapper(*args,**kwargs):
        start=time.time()
        result=func(*args,**kwargs)
        end=time.time()

        print(f"⏱️ [{func.__name__}] 耗时: {end - start:.4f} 秒")
        return result
    return wrapper

@timer
def slow_add(a,b):
    计算两个数的和（但故意慢一点）
    time.sleep(1)
    return a+b

@timer
def fast_multiply(x,y):
    快速乘法
    return x*y

print("测试装饰器效果：")
result1=slow_add(3,5)
print(f"slow_add(3,5)={result1}")

print()
result2=fast_multiply(4,7)
print(f"fast_multiply(4,7)={result2}")

print(f"\n函数名: {slow_add.__name__}")
print(f"函数文档: {slow_add.__doc__}") """


def retry(max_attempts=3,delay=1):

    def decorator(func):

        @wraps(func)
        def wrapper(*args,**kwargs):

            last_exception=None

            for attempt in range(1,max_attempts+1):
                try:
                    print(f"🔵 第 {attempt} 次尝试...")
                    return func(*args,**kwargs)

                except (ConnectionError,TimeoutError) as e:
                    last_exception=e
                    print(f"🔴 第 {attempt} 次失败: {e}")

                    if attempt < max_attempts:
                        print(f"⏳ 等待 {delay} 秒后重试...")
                        time.sleep(delay)

            print(f"❌ 经过 {max_attempts} 次重试后仍然失败")
            raise last_exception

        return wrapper
    return decorator

@retry(max_attempts=3,delay=0.5)
def fetch_data_from_server(url):
    """
    模拟从服务器获取数据
    有 60% 的概率失败
    """
    import random

    if random.random()<0.6:
        raise ConnectionError(f"无法连接到 {url}")

    return f"成功从 {url} 获取数据"

print("\n"+"="*50)
print("测试重试装饰器：")

for i in range(3):
    print(f"\n--- 第 {i+1} 轮测试 ---")
    try:
        result=fetch_data_from_server("https://api.example/data")
        print(f"✅ {result}")
    except ConnectionError as e:
        print(f"❌ 最终失败: {e}")