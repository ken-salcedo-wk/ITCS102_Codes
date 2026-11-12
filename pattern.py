#task 2 Triangle
n = 7
m = 13
for x in range (n):
    for y in range (m):
        if x == 6 or x == 12\
        or y - x == 6 or y + x == 6 or x + y == 18:
            print("*", end ="")
        else:
            print (" ", end = "")
    print(" ")

n= 5
for x in range(n):
    for y in range(n):
        if x == 0 or x == 4 or x + y == 4:
            print("*", end ="")
        else:
            print (" ", end ="")
    print()