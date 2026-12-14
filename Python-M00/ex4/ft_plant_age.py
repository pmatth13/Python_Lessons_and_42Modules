def ft_plant_age():
    age = int(input("Enter plant age in days: "))
    if age < 0:
        print("Choose a number more or equal than 0")
    elif age <= 60:
        print("Plant needs more time to grow.")
    else:
        print("Plant is ready to harvest!")
