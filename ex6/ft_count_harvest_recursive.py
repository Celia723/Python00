""" def ft_count_harvest_recursive(days, n: int = 1) -> None:
    if (n == 1):
        days = int(input("Days until harvest: "))
    if (n <= days):
        print(f"Day {n}")
        ft_count_harvest_recursive(n + 1, days)
    else:
        print("Harvest time!") """

""" def ft_count_harvest_recursive () -> None:
    days = int(input("Days until harvest: "))
    n = 1
    def aux(days, n) -> None:
        while (n <= days):
            print(f"Day {n}")
            n += 1
    aux(days, n)
    print("Harvest time!") """


def ft_count_harvest_recursive() -> None:
    days = int(input("Days until harvest: "))

    def aux(n: int) -> None:
        if (n <= days):
            print(f"Day {n}")
            aux(n + 1)
    aux(1)
    print("Harvest time!")
