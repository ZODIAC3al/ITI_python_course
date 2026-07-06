def reduce_adjacent(lst):
    if not lst:
        return []
    result = [lst[0]]
    for item in lst[1:]:
        if item != result[-1]:
            result.append(item)
    return result


def split_half(s):
    half_len = (len(s) + 1) // 2
    return s[:half_len], s[half_len:]


def combine_strings(a, b):
    a_front, a_back = split_half(a)
    b_front, b_back = split_half(b)
    return a_front + b_front + a_back + b_back


def all_different(seq):
    return len(seq) == len(set(seq))


def bubble_sort(lst):
    n = len(lst)
    for i in range(n):
        for j in range(0, n - i - 1):
            if lst[j] > lst[j + 1]:
                lst[j], lst[j + 1] = lst[j + 1], lst[j]
    return lst


import random


def guess_game():
    target = random.randint(1, 100)
    tries = 10
    guessed = set()

    while tries > 0:
        try:
            guess = int(input(f"Tries left: {tries}. Enter your guess (1-100): "))
        except ValueError:
            print("Please enter a valid number.")
            continue

        if guess < 1 or guess > 100:
            print("Number not allowed (must be between 1 and 100).")
            continue

        if guess in guessed:
            print("You already guessed that number. Try a different one.")
            continue

        guessed.add(guess)

        if guess == target:
            print("Congratulations! You guessed correctly!")
            target = random.randint(1, 100)
            guessed.clear()
            print(f"New number generated! Continue with remaining tries: {tries}")
        elif guess < target:
            print("Your guess is smaller than the target.")
            tries -= 1
        else:
            print("Your guess is bigger than the target.")
            tries -= 1

    again = input("You ran out of tries! Play again? (y/n): ")
    if again.lower() == 'y':
        guess_game()


if __name__ == "__main__":
    print(reduce_adjacent([1, 2, 2, 3.3, 3, 4, 5, 5]))
    print(combine_strings("abcde", "xyz"))
    print(all_different([1, 5, 7, 9]))
    print(all_different([2, 4, 5, 5, 7, 9]))
    print(bubble_sort([64, 34, 25, 12, 22, 11, 90]))
    guess_game()
