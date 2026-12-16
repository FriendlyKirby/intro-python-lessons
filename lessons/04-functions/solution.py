"""Lesson 4: Functions (solution)."""


def celsius_to_fahrenheit(celsius):
    return celsius * 9 / 5 + 32


def is_even(n):
    return n % 2 == 0


def biggest_of_three(a, b, c):
    biggest = a
    if b > biggest:
        biggest = b
    if c > biggest:
        biggest = c
    return biggest


def make_title(name, title="Captain"):
    return f"{title} {name}"


def repeat_word(word, times=2, separator=" "):
    return separator.join([word] * times)


def describe_number(n):
    if is_even(n):
        return f"{n} is even"
    return f"{n} is odd"


if __name__ == "__main__":
    print(celsius_to_fahrenheit(100))
    print(make_title("Kirby"))
