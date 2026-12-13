import asyncio
import aiohttp


async def fetch_content(url: str):
    try:
        async with aiohttp.ClientSession() as session:
            timeout = aiohttp.ClientTimeout(total=10)
            async with session.get(url, timeout=timeout) as resp:
                await resp.text()
                return resp.status
    except asyncio.TimeoutError:
        return "Timeout Error"
    except aiohttp.ClientError:
        return "Connection Error"


async def fetch_all(urls: list):
    tasks = [fetch_content(url) for url in urls]
    results = await asyncio.gather(*tasks)
    for url, status in zip(urls, results):
        print(f"URL: {url}, Status: {status}")


asyncio.run(fetch_all([
    "https://httpbin.org/delay/3",
    "https://httpbin.org/delay/2",
    "https://httpbin.org/delay/4",
    "https://httpbin.org/wrong/",
    "https://httpbin.org/delay/1",
    "https://hard.rozetka.com.ua/ua/videocards/c80087/"
]))


