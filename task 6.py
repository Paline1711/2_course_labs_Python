import time
import numpy as np
class Timer:
    def __enter__(self):
        self.start = time.time()
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        end = time.time()
        elapsed = end - self.start
        print(f"Время выполнения блока: {elapsed:.6f} секунд")

with Timer():
# Пример матр операций — умножение больших матриц
    size = 500
    A = np.random.rand(size, size)
    B = np.random.rand(size, size)
    C = np.dot(A, B)