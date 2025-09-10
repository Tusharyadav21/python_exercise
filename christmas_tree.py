def chris_tree(segment, height):
    max_stars = (2 * segment) + (2 * height) - 3
    mid = int((max_stars / 2)+1)
    for i in range(segment):
        for j in range(height):
            print("_" * (3), "*"*(i+(2*j)))


segment = int(input())
height = int(input())
chris_tree(segment, height)
