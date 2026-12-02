def is_palindrome(text, start=0):

    if text[start] != text[-1-start]:
        return False
    if start == len(text)//2:
        return True
    return is_palindrome(text, start+1)

print(is_palindrome("bbb"))

