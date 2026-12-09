import multiprocessing
import math
import time


N = 1000


def calculate_product(numbers):
    start, end = numbers
    return math.prod(range(start, end + 1))


def sequential_factorial():
    print("\n--- Последовательное вычисление ---")
    start_time = time.perf_counter()
    result = math.factorial(N)
    end_time = time.perf_counter()
    execution_time = end_time - start_time
    print(f"Факториал числа {N}:")
    print(result)
    print(f"Время выполнения: {execution_time:.4f} секунд")
    return result, execution_time


def multiprocessing_factorial():
    print("\n--- Многопроцессорное вычисление ---")
    start_time = time.perf_counter()
    number_of_processes = min(multiprocessing.cpu_count(), N)
    chunk_size = (N + number_of_processes - 1) // number_of_processes
    chunks = []
    for i in range(1, N + 1, chunk_size):
        end = min(i + chunk_size - 1, N)
        chunks.append((i, end))
    with multiprocessing.Pool(processes=number_of_processes) as pool:
        results = pool.map(calculate_product, chunks)
    result = math.prod(results)
    end_time = time.perf_counter()
    execution_time = end_time - start_time
    print(f"Факториал числа {N}:")
    print(result)
    print(f"Количество процессов: {number_of_processes}")
    print(f"Время выполнения: {execution_time:.4f} секунд")
    return result, execution_time


if __name__ == "__main__":
    sequential_result, sequential_time = sequential_factorial()
    parallel_result, parallel_time = multiprocessing_factorial()
    print("\n--- Сравнение результатов ---")
    print(f"Последовательное время: {sequential_time:.4f} секунд")
    print(f"Многопроцессорное время: {parallel_time:.4f} секунд")
    if sequential_result == parallel_result:
        print("Результаты совпадают!")
    if parallel_time > 0:
        speedup = sequential_time / parallel_time
        print(f"Ускорение: {speedup:.2f} раз")
