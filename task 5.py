import random

numbers = [random.randint(1, 100) for _ in range(10)]
print(numbers)
How_many_nums = len(numbers)
print(f"... elements: {How_many_nums}")

reverses_list = numbers[::-1]
print(f"Reversed list: {reverses_list}")

last_element = numbers[-1]
print(last_element)