import asyncio

async def task1():
    print("Task 1 started")
    await asyncio.sleep(3)
    print("Task 1 Finished")

async def task2():
    print("Task 2 started")
    await asyncio.sleep(4)
    print("Task 2 Finished")

async def task3():
    print("Task 3 started")
    await asyncio.sleep(5)
    print("Task 3 Finished")

async def main():
    await asyncio.gather(task1(),task2(),task3()) # runs all tasks

asyncio.run(main())

