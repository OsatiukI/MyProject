import asyncio
import aiohttp


async def fetch_content(url: str):
    try:
        async with aiohttp.ClientSession() as session:
            async with session.get(url) as resp:
                return resp.status
    except aiohttp.ClientError:
        return "Error"


async def fetch_all(urls: list):
    tasks = []
    for url in urls:
        tasks.append(fetch_content(url))
    status = await asyncio.gather(*tasks)
    for url, status in zip(urls, status):
        print(f"URL: {url}, Status: {status}")


async def main():
    await fetch_all(urls)


urls = [
    "https://httpbin.org/delay/3",
    "https://httpbin.org/delay/2",
    "https://httpbin.org/delay/4",
    "https://httpbin.org/wrong/",
    "https://httpbin.org/delay/1",
    "https://hard.rozetka.com.ua/ua/videocards/c80087/"
]


asyncio.run(main())


