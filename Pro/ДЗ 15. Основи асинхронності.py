import random
import time
import asyncio


async def dowload_page(url):
    time_start = time.time()
    await asyncio.sleep(random.randint(1, 5))
    print(f" Адресс: {url}")
    print(f"Время обработки: {time.time() - time_start:.4f} секунд")


async def main(urls: list):
    tasks = []
    for url in urls:
        tasks.append(dowload_page(url))
    await asyncio.gather(*tasks)

urls = [
    "https://www.google.com",
    "https://www.python.org",
    "https://www.wikipedia.org",
    "https://www.github.com",
    "https://www.example.com",
    "https://www.microsoft.com",
    "https://www.apple.com"
]


if __name__ == "__main__":
    asyncio.run(main(urls))