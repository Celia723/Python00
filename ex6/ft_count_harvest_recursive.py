def ft_count_harvest_recursive(days, n: int = 1) -> None:
    if (n == 1):
        days = int(input("Days until harvest: "))
    if (n <= days):
        print(f"Day {n}")
        ft_count_harvest_recursive(n + 1, days)
    else:
        print("Harvest time!")
