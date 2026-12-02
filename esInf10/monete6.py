def pay(coins,amount):
    if amount == 0:
        return []
    if amount > 0 and len(coins) == 0:
        return None

    head = coins[0]
    tail = coins[1:]
    if head <= amount:
        result = pay(tail,amount-head)
        return [head] + result
    else:
        return pay(tail, amount)


print(pay([5,2,2,10,1], 9))