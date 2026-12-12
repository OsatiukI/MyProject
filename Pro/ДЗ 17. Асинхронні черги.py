import asyncio
import random


async def main():
    queue = asyncio.Queue(maxsize=5)
    print("Запуск производителя и потребителей.")
    await asyncio.gather(producer(queue),consumer(queue, "Consumer 1"),
                         consumer(queue, "Consumer 2"))
    print("\nВсе задачи завершены.")
    print(f"Элементов осталось: {queue.qsize()}")



async def producer(queue):
    for task in range(10):
        job = f"Залание {task + 1}"
        print(f"\nСоздаёт: {job}")
        await queue.put(job)
        print(f"Добавлено: {job}")
        print(f"Размер очереди: {queue.qsize()}/5")
        await asyncio.sleep(1)
    for _ in range(2):
        await queue.put(None)
    print("\nВсе задания отправлены.")


async def consumer(queue, name):
    while True:
        print(f"\n{name} Ожидает задание...")
        task = await queue.get()
        if task is None:
            print(f"{name} Получен сигнал остановки.")
            queue.task_done()
            return
        print(f"{name} Получил: {task}")
        print(f"Осталось заданий: {queue.qsize()}")
        delay = random.uniform(5, 7)
        print(f"{name} Обрабатывает {task} ({delay:.2f} сек.)")
        await asyncio.sleep(delay)
        print(f"{name} Завершил: {task}")
        queue.task_done()


asyncio.run(main())



