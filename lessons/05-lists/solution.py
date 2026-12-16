"""Lesson 5: Lists (solution)."""


def average(numbers):
    if len(numbers) == 0:
        return 0
    total = 0
    for n in numbers:
        total += n
    return total / len(numbers)


def largest(numbers):
    if len(numbers) == 0:
        return None
    biggest = numbers[0]
    for n in numbers:
        if n > biggest:
            biggest = n
    return biggest


def count_over(numbers, limit):
    count = 0
    for n in numbers:
        if n > limit:
            count += 1
    return count


def remove_negatives(numbers):
    result = []
    for n in numbers:
        if n >= 0:
            result.append(n)
    return result


def reverse_list(items):
    return items[::-1]


def numbered(items):
    result = []
    for position, item in enumerate(items, start=1):
        result.append(f"{position}. {item}")
    return result


if __name__ == "__main__":
    scores = [7, 3, 9]
    print(average(scores), largest(scores))
