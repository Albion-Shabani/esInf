def all_below(data, limit):
    if len(data) == 0:
        return False
    head = data[0]
    if head < limit:
        return False
    return all_below(data[1:], limit)
    