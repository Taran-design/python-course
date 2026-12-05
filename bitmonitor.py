print("=== My Smart Switch Bit Monitor ===")

switches = 0

while True:
    print("\n--- Smart Home Menu ---")
    print("1. Turn ON a switch")
    print("2. Turn OFF a switch")
    print("3. Check a switch")
    print("4. Display all switches")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        position = int(input("Enter switch number (0-7): "))
        switches = switches | (1 << position)
        print("Switch turned ON!")

    elif choice == "2":
        position = int(input("Enter switch number (0-7): "))
        switches = switches & ~(1 << position)
        print("Switch turned OFF!")

    elif choice == "3":
        position = int(input("Enter switch number (0-7): "))
        if switches & (1 << position):
            print("Switch is ON")
        else:
            print("Switch is OFF")

    elif choice == "4":
        print("\nSwitch Status:")
        print("Binary:", format(switches, "08b"))

        for i in range(8):
            if switches & (1 << i):
                print("Switch", i, ": ON")
            else:
                print("Switch", i, ": OFF")

    elif choice == "5":
        print("Exiting Smart Switch Monitor...")
        break

    else:
        print("Invalid choice. Try again.")