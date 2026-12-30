def ft_seed_inventory(seed_type: str, quantity: int, unit: str) -> None:
    product = seed_type.capitalize()
    if unit == "packets":
        print(f"{product} seeds: {quantity} packets available")
    elif unit == "grams":
        print(f"{product} seeds: {quantity} grams total")
    elif unit == "area":
        print(f"{product} seeds: covers {quantity} square meters")
    else:
        print("Unknown unit type")
