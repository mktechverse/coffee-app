MENU = {
    1: ("Espresso",80),
    2: ("Latte",120),
    3: ("Capuccino",150)
}

def show_menu():
    print("\n ====COFFEE MENU ====")
    for num,(name,price) in MENU.items():
        print(f"{num}.{name} - Rs{price}")
    print("0. Exit")

def take_order():
    grand_total = 0

    while True:
        show_menu()
        choice = input("Select coffee (number): ").strip()

        if choice == "0":
            print("\nThanks for visiting!")
            break
        
        try:
            choice = int(choice)
            if choice not in MENU:
                print("Invalid option! Try again.")
                continue
        except ValueError:
            print("Please enter a number.")
            continue

        name, price = MENU[choice]

        qty_input = input("Enter Quantity: ").strip()
        try:
            qty = int(qty_input)
            if qty <= 0:
                print("Quantity must be 1 or more. ")
                continue

        except ValueError:
            print("Please enter a valid integer quantity. ")
            continue

        total = price * qty
        grand_total += total

        print(f"\nb{name} x {qty} =Rs{total}\n")

        cont = input("Place another order? (y/n): ").strip().lower()
        if cont !="y":
            break
    
    print("\n================")
    print(f"YOUR FINAL ORDER TOTAL = Rs{grand_total}")
    print("==================\n")

def main():
    print("Welcome to Minimal Coffee App!")
    take_order()

if __name__=="__main__":
    main()