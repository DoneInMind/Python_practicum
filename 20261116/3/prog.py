class Undead(Exception):
    pass


class Skeleton(Undead):
    pass


class Zombie(Undead):
    pass


class Ghoul(Undead):
    pass


def necro(a):
    remainder = a % 3
    if remainder == 0:
        raise Skeleton
    if remainder == 1:
        raise Zombie
    raise Ghoul


x, y = eval(input())
for value in range(x, y):
    try:
        necro(value)
    except Skeleton:
        print("Skeleton")
    except Zombie:
        print("Zombie")
    except Undead:
        print("Generic Undead")
