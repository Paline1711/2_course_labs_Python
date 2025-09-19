import numpy as np

# Установка рандомного генератора
np.random.seed(0)

# Генерация матриц A и B размером 5x5
A = np.random.randint(1, 11, (5, 5))
B = np.random.randint(1, 11, (5, 5))

print("Матрица A:\n", A)
print("\nМатрица B:\n", B)

# Поэлементное произведение матриц
elementwise_product = A * B
print("\nПоэлементное произведение матриц A и B:\n", elementwise_product)

# Матричное произведение
matrix_product = A @ B
print("\nМатричное произведение матриц A и B:\n", matrix_product)

# Определитель матрицы A
det_A = np.linalg.det(A)
print("\nОпределитель матрицы A:", det_A)

# Транспонированная матрица B
B_transposed = B.T
print("\nТранспонированная матрица B:\n", B_transposed)

# Обратная матрица для A (если определитель != 0)
if np.abs(det_A) > 1e-10:
    A_inv = np.linalg.inv(A)
    print("\nОбратная матрица для A:\n", A_inv)
else:
    print("\nОбратная матрица для A не существует, так как определитель равен 0.")

# Решение системы линейных уравнений A * x = C, где C – вектор-столбец сумм строк A
C = A.sum(axis=1).reshape(-1, 1)
print("\nВектор столбец C (суммы строк матрицы A):\n", C)

if np.abs(det_A) > 1e-10:
    x = np.linalg.solve(A, C)
    print("\nРешение системы A * x = C:\n", x)
else:
    print("\nРешение системы невозможно, так как матрица A вырождена (нет обратной).")