""" name: str = "元宝"
age: int = 25
height: float = 1.75
is_active: bool = True

def greet(name: str,age: int) -> str:
    return f"你好 {name},你今年 {age} 岁"

result = greet("小明",18)
print(result) """

""" from typing import List, Dict, Tuple, Set

# 列表，元素都是整数
prices: List[int] = [100,200,300]
# 字典，键是字符串，值是整数
scores: Dict[str,int] = {"语文": 90,"数学": 95}
# 元组，固定长度且各位置类型不同
person: Tuple[str, int, float] = ("张三",30,175.5)
# 集合，元素都是字符串
tags: Set[str] = {"python","教程","基础"} """

""" from typing import Optional, Union


def find_user(user_id: int) -> Optional[str]:
    
    users = {1: "Alice",2: "Bob"}
    return users.get(user_id)


def process_input(data: Union[str,int]) -> str:
    
    return str(data)

print(find_user(1))
print(find_user(3))
print(process_input(42)) """

""" from typing import List,Tuple

Coordinate = Tuple[float,float]
Polygon = List[Coordinate]

def calculate_area(polygon: Polygon) -> float:
    return 0.0

triangle: Polygon = [(0.0,0.0),(1.0,0.0),(0.5,1.0)]
area = calculate_area(triangle) """

""" def add(x: int,y: int) -> int:
    return x+y

add("hello","world") """

import time

def fetch_data(url):
    print(f"开始下载{url}")
    time.sleep(2)
    print(f"完成下载{url}")
    return f"{url}的数据"

start = time.time()
data1 = fetch_data("url1")
data2 = fetch_data("url2") 
data3 = fetch_data("url3")
print(f"总耗时: {time.time() - start:.2f}秒")

import asyncio

async def fetch_data_async(url):
    print(f"开始下载{url}")
    await asyncio.sleep(2)
    print(f"完成下载{url}")
    return f"{url}的数据"

async def main():
    tasks = [
        fetch_data_async("url1"),
        fetch_data_async("url2"),
        fetch_data_async("url3"),
    ]
    results = await asyncio.gather(*tasks)
    print(results)

start = time.time()
asyncio.run(main())
print(f"总耗时:{time.time() - start:.2f}秒")

""" import asyncio

async def hello():
    print("hello")
    await asyncio.sleep(1)
    print("World")

asyncio.run(hello()) """

