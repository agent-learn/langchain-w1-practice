""" import asyncio
import time

async def simulate_io_task(task_id: int,delay: int) -> str:
    print(f"[{time.strftime('%H:%M:%S')}]任务{task_id}开始，预计耗时{delay}秒")

    await asyncio.sleep(delay)

    print(f"[{time.strftime('%H:%M:%S')}]任务{task_id}完成")
    return f"任务{task_id}的结果" """

""" async def main():
    task1 = asyncio.create_task(simulate_io_task(1,3))
    task2 = asyncio.create_task(simulate_io_task(2,2))
    task3 = asyncio.create_task(simulate_io_task(3,1))

    result1 = await task1
    result2 = await task2
    result3 = await task3

    print(f"\n结果汇总:")
    print(result1)
    print(result2)
    print(result3)

asyncio.run(main()) """

""" import time

def sync_main():
    def sync_task(task_id,delay):
        print(f"同步任务{task_id}开始")
        time.sleep(delay)
        print(f"同步任务{task_id}结束")
        return f"结果{task_id}"

    start = time.time()
    sync_task(1,3)
    sync_task(2,2)
    sync_task(3,1)
    print(f"同步总耗时:{time.time() - start:.2f}秒")

async def async_main():
    start = time.time()
    tasks = [
        simulate_io_task(1,3),
        simulate_io_task(2,2),
        simulate_io_task(3,1),
    ]
    await asyncio.gather(*tasks)
    print(f"异步总耗时:{time.time() - start:.2f}秒")

print("=== 同步版本 ===")
sync_main()
print("\n=== 异步版本 ===")
asyncio.run(async_main()) """

import asyncio
import aiohttp

async def fetch_url(session,url):
    async with session.get(url) as response:
        return await response.text()

async def main():
    urls = [
        "https://api.github.com",
        "https://httpbin.org/get",
        "https://jsonplaceholder.typicode.com/posts/1",
    ]

    async with aiohttp.ClientSession() as session:
        tasks = [fetch_url(session,url) for url in urls]
        responses = await asyncio.gather(*tasks)

        for url,content in zip(urls,responses):
            print(f"{url}:{len(content)}字符")

asyncio.run(main())