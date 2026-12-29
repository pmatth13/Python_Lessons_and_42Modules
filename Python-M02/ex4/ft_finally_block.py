class GardenError(Exception):
    def __init__(self, message: str = "Unknown garden error") -> None:
        super().__init__(message)


class PlantError(GardenError):
    def __init__(self, message: str = "Unknown plant error") -> None:
        super().__init__(message)


def water_plant(plant_name: str) -> None:
    plant_name_capitalize = plant_name.capitalize()
    if plant_name != plant_name_capitalize:
        raise PlantError(f"Invalid plant name to water: '{plant_name}'")
    print(f"Watering {plant_name}: [OK]")


def test_watering_system(list_plant: list[str]) -> None:
    print("Opening watering system")
    try:
        for plant in list_plant:
            water_plant(plant)
    except PlantError as e:
        print(f"Caught PlantError: {e}")
        print(".. ending tests and returning to main")
        return
    finally:
        print("Closing watering system")


if __name__ == "__main__":
    print("=== Garden Watering System ===")
    print()

    list1 = ["Tomato", "Lettuce", "Carrots"]
    list2 = ["Tomato", "lettuce"]

    print("Testing valid plants...")
    test_watering_system(list1)

    print()
    print("Testing invalid plants...")
    test_watering_system(list2)

    print()
    print("Cleanup always happens, even with errors!")
