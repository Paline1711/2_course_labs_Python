import random

list = [random.randint(-10, 10) for _ in range(15)]

positive_nums = [число for число in исходный_список if число > 0]

kvadrati_nums = [число**2 for число in исходный_список]

print(f"the start list: {list}")
print(f"the list of positiv nums: {positive_nums}")
print(f"the list of n^2: {kvadrati_nums}")