def ft_count_harvest_recursive():
    x = int(input("Days until harvest: "))
    i = 1
    ft_helper(i, x)


def ft_helper(i, x):
    if (i == x + 1):
        print("Harvest time!")
    else:
        print(f"Day {i}")
        ft_helper(i + 1, x)
