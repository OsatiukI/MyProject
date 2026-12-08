import requests
import threading
import time


urls = [
    "https://www.example.com",
    "https://www.python.org",
    "https://www.wikipedia.org",
    "https://www.github.com",
    "https://www.google.com"
]


def download_file(url):
    try:
        response = requests.get(url, timeout=15)
        response.raise_for_status()
        print(f"Загрудено: {url}")
        return response.text

    except requests.RequestException as error:
        print(f"Ошибка загрузки {url}: {error}")
        return None


def sequential_download():
    print("\n--- Последовательная занрущка ---")
    start_time = time.time()
    results = []
    for url in urls:
        results.append(download_file(url))
    end_time = time.time()
    return results, end_time - start_time


def threaded_download():
    print("\n--- Многопотоковая загрузка ---")
    start_time = time.time()
    threads = []
    for url in urls:
        thread = threading.Thread(target=download_file,args=(url,))
        threads.append(thread)
        thread.start()

    for thread in threads:
        thread.join()
    end_time = time.time()
    return end_time - start_time


if __name__ == "__main__":

    sequential_results, sequential_time = sequential_download()
    threaded_time = threaded_download()
    print("\n--- Результаты ---")
    print(f"Последовательное: {sequential_time:.2f} секунд")
    print(f"Многопотоковое: {threaded_time:.2f} секунд")
    if threaded_time > 0:
        speedup = sequential_time / threaded_time
        print(f"Быстрее: {speedup:.2f} раз")
