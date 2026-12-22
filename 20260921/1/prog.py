n = int(input())
a = b = c = False
if n % 2 == 0 and n % 25 == 0:
    a = True
if n % 2 != 0 and n % 25 == 0:
    b = True
if n % 8 == 0:
    c = True
print("A", "+" if a else "-", "B", "+" if b else "-", "C", "+" if c else "-")
