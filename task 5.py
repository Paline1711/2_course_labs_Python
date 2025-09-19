import math
def safe_apply(func, data):
    results = []
    errors = []
    for element in data:
        try:
            result = func(element)
            results.append(result)
        except Exception as e:
            errors.append((element, e))
    return results, errors

# Демонстрация работы:
data = ['4', '16', 'text', '-25', '9.0']

# Лямбда функция, вычисляющая квадратный корень из числа, предварительно преобразует строку в float
sqrt_safe = lambda x: math.sqrt(float(x))

results, errors = safe_apply(sqrt_safe, data)

print("Результаты:")
for r in results:
    print(r)

print("\nОшибки:")
for elem, exc in errors:
    print(f"Элемент: {elem}, Ошибка: {type(exc).__name__} - {exc}")