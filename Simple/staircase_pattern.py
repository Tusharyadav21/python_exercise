# Staircase Pattern
# Print a right-aligned staircase of # symbols of size n.

#
##
###
####


def stairs(n: int) -> None:
    i = 1
    for i in range(n + 1):
        # print(" " * (n - i), "#" * i)
        # print("#" * i, " " * (n - i))
        print("#" * i, " " * (n - i), " " * (n - i), "#" * i)


stairs(n=20)
