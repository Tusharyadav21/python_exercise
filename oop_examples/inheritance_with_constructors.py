class A:

    def __init__(self):
        print("In A init")

    def feature1(self):
        print("Feature 1 Working")

    def feature2(self):
        print("Feature 2 Working")


class B(A):

    def __init__(self):
        super().__init__()
        print("In B init")

    def feature3(self):
        print("Feature 3 Working")

    def feature4(self):
        print("Feature 4 Working")


#class C(A):


# def __init__(self):
# super().__init__()
# print("In C init")


b = B()  # constructor in B but still printing class A constructor
# only when constructor is missing in B
a = A()  # will print constructor of class A

#c1 = C()
