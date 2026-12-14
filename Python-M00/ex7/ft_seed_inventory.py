def ft_seed_inventory(seed_type: str, quantity: int, unit: str) -> None:
    if unit == "area":
        print(f"{seed_type.capitalize()} seeds: covers {quantity} square"
              " meters")
    elif unit == "grams":
        print(f"{seed_type.capitalize()} seeds: {quantity} {unit} total")
    elif unit == "packets":
        print(f"{seed_type.capitalize()} seeds: {quantity} {unit} available")
    else:
        print("Unknown unit type")
