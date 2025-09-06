first = int(input("Inter the first number"))
second = int(input("Inter the second number"))
third = int(input("Inter the third number"))
if first <= second and first <= third:
    minimum = first
elif second <= first and second <= third:
    minimum = second
else:
    minimum = third

print(f"Minimum is: {minimum}")