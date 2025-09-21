string = "amanaplanacanalpanama"


def palindrome_check(string: str) -> bool:
    string = string.lower()
    if string == string[::-1]:
        return True
    return False


def palindrome_check2(string: str) -> bool:
    string = string.lower()
    l = 0
    r = len(string) - 1

    while l < r:
        if string[l] != string[r]:
            return False

        l += 1
        r -= 1

    return True


print(palindrome_check(string))
print(palindrome_check2(string))
