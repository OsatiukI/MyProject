import threading
import time


FILES = ["file1.txt", "file2.txt", "file3.txt", "file4.txt"]
SEARCH_TEXT = "Python"


def search_in_file(filename):
    count = 0
    try:
        with open(filename, "r", encoding="utf-8") as file:
            for line_number, line in enumerate(file, start=1):
                if SEARCH_TEXT in line:
                    count += line.count(SEARCH_TEXT)
        return count
    except FileNotFoundError:
        print(f"Файл не найден: {filename}")
        return 0


def sequential_search():
    print("\n--- Последовательный поиск ---")
    start_time = time.time()
    results = {}
    for filename in FILES:
        results[filename] = search_in_file(filename)
    end_time = time.time()
    for filename, count in results.items():
        print(f"{filename}: найдено {count} совпадений")
    execution_time = end_time - start_time
    print(f"Время выполнения: {execution_time:.4f} секунд")
    return results, execution_time


def threaded_search():
    print("\n--- Многопоточный поиск ---")
    start_time = time.time()
    results = {}
    threads = []
    def worker(filename):
        results[filename] = search_in_file(filename)
    for filename in FILES:
        thread = threading.Thread(target=worker,args=(filename,))
        threads.append(thread)
        thread.start()
    for thread in threads:
        thread.join()
    end_time = time.time()
    for filename, count in results.items():
        print(f"{filename}: найдено {count} совпадений")
    execution_time = end_time - start_time
    print(f"Время выполнения: {execution_time:.4f} секунд")
    return results, execution_time


if __name__ == "__main__":
    sequential_results, sequential_time = sequential_search()
    threaded_results, threaded_time = threaded_search()
    print("\n--- Сравнение результатов ---")
    print(f"Последовательное время: {sequential_time:.4f} секунд")
    print(f"Многопоточное время: {threaded_time:.4f} секунд")