def is_valid(digits):
    
    if len(digits) == 1:
        return digits
    if len(digits) == 0 or (digits[-1] < "0" or digits[-1] > "9") or (digits[-2] < "0" or digits[-2] > "9"):
        raise ValueError("lista non valida")

    cifra = int(digits[-2])*2 if int(digits[-2])*2 < 10 else int(digits[-2])*2 -9

    return (cifra + int(digits[-1])+ int(is_valid(digits[:-2])))

print(is_valid("79927398713") % 10 == 0 )