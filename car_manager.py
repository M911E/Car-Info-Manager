# Car Info Manager
# Written by Modi 

cars = []

def add_car():
    brand = input("Enter car brand: ")
    model = input("Enter car model: ")
    year = input("Enter year of manufacture: ")
    car = {"brand": brand, "model": model, "year": year}
    cars.append(car)
    print("Car added successfully!\n")

def show_cars():
    if not cars:
        print("No cars available.\n")
    else:
        print("Car List:")
        for i, car in enumerate(cars, 1):
            print(f"{i}. {car['brand']} {car['model']} ({car['year']})")
        print()

def search_car():
    keyword = input("Enter brand or model to search: ").lower()
    found = [car for car in cars if keyword in car['brand'].lower() or keyword in car['model'].lower()]
    if not found:
        print("No matching car found.\n")
    else:
        print("Search Results:")
        for car in found:
            print(f"{car['brand']} {car['model']} ({car['year']})")
        print()

def main_menu():
    while True:
        print("Car Info Manager")
        print("1. Add Car")
        print("2. Show Cars")
        print("3. Search Car")
        print("4. Exit")
        choice = input("Enter your choice: ")
        if choice == "1":
            add_car()
        elif choice == "2":
            show_cars()
        elif choice == "3":
            search_car()
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice, try again.\n")

main_menu()
