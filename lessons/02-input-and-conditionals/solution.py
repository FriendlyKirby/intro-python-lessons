"""Lesson 2: Input and conditionals (solution)."""


def sign_of(n):
    if n > 0:
        return "positive"
    elif n < 0:
        return "negative"
    else:
        return "zero"


def grade_letter(score):
    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    elif score >= 60:
        return "D"
    else:
        return "F"


def can_ride(height_cm, age):
    return height_cm >= 120 and age >= 8


def fizz_word(n):
    if n % 3 == 0 and n % 5 == 0:
        return "FizzBuzz"
    elif n % 3 == 0:
        return "Fizz"
    elif n % 5 == 0:
        return "Buzz"
    else:
        return str(n)


def greeter():
    name = input("What is your name? ")
    mood = input("How are you (good/bad)? ").lower()
    if mood == "good":
        print(f"Great to hear, {name}!")
    elif mood == "bad":
        print(f"Sorry to hear that, {name}.")
    else:
        print(f"Thanks for sharing, {name}.")


if __name__ == "__main__":
    greeter()
