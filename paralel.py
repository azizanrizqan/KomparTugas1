from multiprocessing import Process, Queue
import os

def partial_sum(start, end, q):
    total = 0
    for i in range(start, end):
        total += i * i
    q.put(total)


def sum_of_squares_parallel(n):
    num_processes = os.cpu_count()
    chunk_size = n // num_processes

    processes = []
    q = Queue()

    for i in range(num_processes):
        start = i * chunk_size + 1
        end = (i + 1) * chunk_size + 1 if i != num_processes - 1 else n + 1

        p = Process(target=partial_sum, args=(start, end, q))
        processes.append(p)
        p.start()

    for p in processes:
        p.join()

    total = 0
    for _ in range(num_processes):
        total += q.get()

    return total


if __name__ == "__main__":
    n = 10_000_000
    result = sum_of_squares_parallel(n)
    print("Hasil Parallel:", result)