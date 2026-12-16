"""Lesson 1: Printing and variables (solution)."""


def print_banner(text):
    border = "*" * (len(text) + 4)
    print(border)
    print("* " + text + " *")
    print(border)


def make_greeting(name):
    return f"Hello, {name}! Welcome to Python."


def pet_summary(name, age, animal):
    return f"{name} is a {age}-year-old {animal}."


def dog_years(age):
    return age * 7


def rectangle_area(width, height):
    return width * height


def snack_total(price, count):
    total = price * count
    return f"${total:.2f}"


if __name__ == "__main__":
    print_banner("Hello Python")
    print(make_greeting("Sam"))
