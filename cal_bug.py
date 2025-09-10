class InputClass:
    def __init__(self, num1, num2):
     self.num1=num1
     self.num2=num2

    def input(self):
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))


def add(x, y):
    return x + y


def subtract(x, y):
    return x - y


def multiply(x, y):
    return x * y


def divide(x, y):
    return x / y


print("Select operation. \n 1.Add \n 2.Subtract \n 3.Multiply \n 4.Divide \n 0.Exit \n")

while True:
    # Take input from the user
    choice = input("Enter choice(1/2/3/4/0): ")

    # Check if choice is one of the four options
    if choice in ('1', '2', '3', '4', '0'):


        if choice == '1':
            a=InputClass()
            print(num1, "+", num2, "=", add(num1, num2))

        elif choice == '2':
            two()
            print(num1, "-", num2, "=", subtract(num1, num2))

        elif choice == '3':
            two()
            print(num1, "*", num2, "=", multiply(num1, num2))

        elif choice == '4':
            two()
            print(num1, "/", num2, "=", divide(num1, num2))

        elif choice == '0':
            break
    else:
        print("Invalid Input")
