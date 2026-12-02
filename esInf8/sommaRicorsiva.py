def sum_digits(n):
    if n < 10:
        return n

    return sum_digits(n%10 + sum_digits(n//10))

print(sum_digits(327))