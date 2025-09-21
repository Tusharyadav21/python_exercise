# Check whether two strings are anagrams of each other.


def anagram_check(str1: str, str2: str) -> bool:
    dict1, dict2 = {}, {}

    for char in str1:
        dict1[char] = 1 + dict1.get(char, 0)

    for char in str2:
        dict2[char] = 1 + dict2.get(char, 0)

    if dict1 == dict2:
        return True

    return False


arr = ["eat", "ate"]
print(anagram_check(arr[0], arr[1]))
