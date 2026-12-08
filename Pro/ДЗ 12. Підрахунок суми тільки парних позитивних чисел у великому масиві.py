import random
import multiprocessing
import time


numbers = [random.randint(-100, 1000) for _ in range(10_000_000)]


def calculate_sum(part):
    return sum(part)


def sequential_sum():
    print("\n--- Последовательное ---")
    start_time = time.time()
    result = sum(numbers)
    end_time = time.time()
    execution_time = end_time - start_time
    print(f"Сумма масива: {result}")
    print(f"Время исполениея: {execution_time:.4f} секунд")
    return result, execution_time


def multiprocessing_sum():
    print("\n--- Многопроцесорность ---")
    start_time = time.time()
    number_of_processes = multiprocessing.cpu_count()
    chunk_size = len(numbers) // number_of_processes
    chunks = [
        numbers[i:i + chunk_size]
        for i in range(0, len(numbers), chunk_size)
    ]

    with multiprocessing.Pool(processes=number_of_processes) as pool:
        results = pool.map(calculate_sum, chunks)
    result = sum(results)
    end_time = time.time()
    execution_time = end_time - start_time
    print(f"Сумма масива: {result}")
    print(f"Количество процесов: {number_of_processes}")
    print(f"Время исполнения: {execution_time:.4f} секунд")
    return result, execution_time


if __name__ == "__main__":

    sequential_result, sequential_time = sequential_sum()
    parallel_result, parallel_time = multiprocessing_sum()
    print("\n--- Сравнение ---")
    print(f"Последовательный: {sequential_result}")
    print(f"Мультипроцесорность: {parallel_result}")
    print(f"Послледовательное время: {sequential_time:.4f} секунд")
    print(f"Многопроцесорность занятое время: {parallel_time:.4f} секунд")

    if sequential_result == parallel_result:
        print("Показатели совпадают!")
