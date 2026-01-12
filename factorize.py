import time
from multiprocessing import Pool, cpu_count


def factorize_number(n: int) -> list[int]:
    result = []
    for i in range(1, n + 1):
        if n % i == 0:
            result.append(i)
    return result


def factorize(*numbers):
    return [factorize_number(n) for n in numbers]


def factorize_parallel(*numbers):
    with Pool(cpu_count()) as pool:
        return pool.map(factorize_number, numbers)


if __name__ == "__main__":
    start = time.time()
    factorize(128, 255, 99999, 10651060)
    print("Sync time:", time.time() - start)

    start = time.time()
    factorize_parallel(128, 255, 99999, 10651060)
    print("Parallel time:", time.time() - start)

    a, b, c, d = factorize_parallel(128, 255, 99999, 10651060)

    assert a == [1, 2, 4, 8, 16, 32, 64, 128]
    assert b == [1, 3, 5, 15, 17, 51, 85, 255]
    assert c == [1, 3, 9, 41, 123, 271, 369, 813, 2439, 11111, 33333, 99999]
    assert d == [1, 2, 4, 5, 7, 10, 14, 20, 28, 35, 70, 140,
                 76079, 152158, 304316, 380395, 532553,
                 760790, 1065106, 1521580, 2130212,
                 2662765, 5325530, 10651060]
