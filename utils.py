import random


def roll_two_d6() -> tuple[int, int]:
    random_number_1 = random.randint(1, 6)
    random_number_2 = random.randint(1, 6)
    result = (random_number_1, random_number_2)
    return result

def is_bust(score: int) -> bool:
    return score > 100

def is_exact_100(score: int) -> bool:
    return score == 100

def closer_to_target(a: int, b: int, target: int = 100) -> int | None:
    diff_1 = (target - a)
    diff_2 = (target - b)
    if diff_1 < diff_2:
        return 1
    elif diff_2 < diff_1:
        return 2
    return None







