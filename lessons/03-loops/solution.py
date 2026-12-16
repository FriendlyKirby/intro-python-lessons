"""Lesson 3: Loops (solution)."""


def count_up(n):
    numbers = []
    for i in range(1, n + 1):
        numbers.append(i)
    return numbers


def sum_to(n):
    total = 0
    for i in range(1, n + 1):
        total += i
    return total


def times_table(n):
    lines = []
    for i in range(1, 11):
        lines.append(f"{n} x {i} = {n * i}")
    return lines


def count_vowels(text):
    count = 0
    for letter in text:
        if letter.lower() in "aeiou":
            count += 1
    return count


def stars_triangle(n):
    rows = []
    for i in range(1, n + 1):
        rows.append("*" * i)
    return rows


def countdown(n):
    while n > 0:
        print(n)
        n -= 1
    print("Liftoff!")


def doublings_until(start, target):
    count = 0
    while start < target:
        start *= 2
        count += 1
    return count


if __name__ == "__main__":
    countdown(3)
    print(count_up(5))
