def ft_count_harvest_recursive():
    days_till_harvest = int(input("Days until harvest: "))
    count_days(1, days_till_harvest)


def count_days(day, days_till_harvest):
    if day <= days_till_harvest:
        print(f"Day {day}")
        count_days(day + 1, days_till_harvest)
    else:
        print("Harvest time!")
