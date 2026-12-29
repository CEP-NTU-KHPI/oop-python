#!/usr/bin/python3
# Приклад програми
import typing
from logging import Logger

MODULE_LEVEL_CONSTANT = "Constanta"


def fibo(n):
    """Повертає число Фібоначчі з невід’ємним індексом n."""
    if n < 0:
        raise ValueError("Від’ємний індекс")
    if n == 0:
        return 0
    if n == 1 or n == 2:
        return 1
    return fibo(n-1) + fibo(n-2)

if __name__ == "__main__":
    n = int(input('Введіть число більше за 1: '))
    print(fibo(n))
