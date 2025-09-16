def main():
    prices = [10, 14, 22, 33, 44, 13, 22, 55, 66, 77]
    total_sum = 0

    print("Supermarket")
    print("===========")

    while True:
        try:
            choice = int(input("Please select product (1-10) 0 to Quit: "))
        except ValueError:
            print("Invalid input, please enter a number.")
            continue

        if choice == 0:  
            break
        elif 1 <= choice <= 10:
            price = prices[choice - 1]  
            total_sum += price
            print(f"Product: {choice} Price: {price}")
        else:
            print("Invalid product number. Please choose between 1 and 10.")

    print(f"Total: {total_sum}")
    while True:
        try:
            payment = int(input("Payment: "))
            if payment < total_sum:
                print("Not enough money, please enter again.")
                continue
            break
        except ValueError:
            print("Invalid input, please enter a number.")

    change = payment - total_sum
    print(f"Change: {change}")


if __name__ == "__main__":
    main()
