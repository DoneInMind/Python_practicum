n = int(input())
i = n
limit = n + 3
while i < limit:
    j = n
    while j < limit:
        p = i * j
        t = p
        digit_sum = 0
        while t > 0:
            digit_sum += t % 10
            t //= 10
        if digit_sum == 6:
            print(i, "*", j, "=", ":=)", end=" " if j < limit - 1 else "\n")
        else:
            print(i, "*", j, "=", p, end=" " if j < limit - 1 else "\n")
        j += 1
    i += 1
