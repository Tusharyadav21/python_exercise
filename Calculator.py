print("Welcome to the Basic Calculator")
first_no = float(input("Please input First No. :"))
second_no = float(input("Please input Second No. :"))

operation = int(input("Which operation : \n 1.Add \n 2.Subtract \n 3.Multiplication \n 4.Division \n **Input "
                      "corresponding no."))

if operation == 1:
    print("Addition of ", first_no, " & ", second_no, "is", first_no + second_no)
elif operation == 2:
    print("Subtraction of ", first_no, " & ", second_no, "is", first_no - second_no)
elif operation == 3:
    print("Multiplication of ", first_no, " & ", second_no, "is", first_no * second_no)
elif operation == 4:
    print("Division of ", first_no, " & ", second_no, "is", first_no / second_no)
else:
    print("Invalid Operation")
