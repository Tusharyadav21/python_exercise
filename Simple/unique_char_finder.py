def unique_char_finder(string: str):
    l = 0
    arr = []
    while l < len(string):
        r = l + 1
        while r < len(string):
            if string[l] == string[r]:
                arr.append(string[l])
                break
            r += 1
        l += 1

    for i in string:
        if i not in arr:
            return i

    return False


string = "feiufhwehufiiwjedwfvdejg"
print(unique_char_finder(string))
