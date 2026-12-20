# Q1: Menu-Driven Number theory & pattern suite

while True:
    print("\n----- MAIN MENU -----")
    print("1. Prime Number and Prime Factors")
    print("2. Armstrong and Palindrome")
    print("3. GCD and LCM")
    print("4. Numeric Pyramid")
    print("5. Future Option")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if not choice.isdigit():
        print("Invalid choice! Enter a number.")
        continue

    choice = int(choice)

    if choice == 1:
        num = int(input("Enter a number: "))

        if num > 1:
            count = 0
            print("Prime Factors:")

            for i in range(2, num + 1):
                while num % i == 0:
                    print(i, end=" ")
                    num = num // i
                    count += 1

            print()

        else:
            print("Enter a number greater than 1")

    elif choice == 2:
        num = int(input("Enter a number: "))

        temp = num
        rev = 0
        total = 0

        while temp > 0:
            digit = temp % 10
            rev = rev * 10 + digit
            total = total + digit ** 3
            temp = temp // 10

        if rev == num:
            print("Palindrome Number")
        else:
            print("Not a Palindrome Number")

        if total == num:
            print("Armstrong Number")
        else:
            print("Not an Armstrong Number")

    elif choice == 3:
        a = int(input("Enter first number: "))
        b = int(input("Enter second number: "))

        x = a
        y = b

        while b != 0:
            a, b = b, a % b

        gcd = a
        lcm = abs(x * y) // gcd if gcd != 0 else 0

        print("GCD =", gcd)
        print("LCM =", lcm)

    elif choice == 4:
        rows = int(input("Enter number of rows: "))

        for i in range(1, rows + 1):
            for j in range(1, i + 1):
                print(j, end=" ")
            print()

    elif choice == 5:
        pass

    elif choice == 6:
        print("Program Ended")
        break

    else:
        print("Invalid choice!")
        continue