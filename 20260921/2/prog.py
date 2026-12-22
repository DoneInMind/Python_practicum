total = 0
while total <= 21:
    x = int(input())
    if x <= 0:
        print(x)
        break
    total += x
else:
    print(total)
