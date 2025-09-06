import math
def calculate_circle_area():

    radius = float(input("inter radius"))
    area =  math.pi  * (radius ** 2)
    print(f"Area is: {area:}")
calculate_circle_area()


def is_positive():

    number = float(input("inter a num"))
    if number > 0:
        print("True")
    elif number == 0:
        print("It is 0")
    elif number < 0:
        print("false")
is_positive()