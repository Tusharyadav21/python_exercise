# FizzBuzz with a Twist
# Print numbers from 1 to 100, but replace:
# multiples of 3 with "Fizz"
# multiples of 5 with "Buzz"
# multiples of both with "FizzBuzz".


def fizzbuzz(n: int) -> None:
    result = []
    i = 1
    while i in range(n):
        if i % 5 == 0 and i % 3 == 0:
            result.append("fizzbuzz")
        elif i % 3 == 0:
            result.append("fizz")
        elif i % 5 == 0:
            result.append("buzz")
        else:
            result.append(i)
        i += 1

    print(result)
    return 0


fizzbuzz(n=100)
