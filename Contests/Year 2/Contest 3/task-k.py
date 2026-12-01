n1 = int(input())
n2 = int(input())

if n1 % 2 == 1:
    print("No")
elif n1 == 0 and n2 % 2 == 1:
    print("No")
else:
    ones = n1//2 + n2%2
    twos = n2//2
    print("Yes")
    print(ones, twos)
