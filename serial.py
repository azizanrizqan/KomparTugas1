def sum_of_squares_serial(n):
    total = 0
    for i in range(1, n + 1):
        total += i * i
    return total


if __name__ == "__main__":
    n = 10_000_000
    result = sum_of_squares_serial(n)
    print("Hasil Serial:", result)