# Q1: Functional Data Pipeline & Recursive Toolkit

count = 0

def factorial(n):
    if n == 0:
        return 1
    return n * factorial(n - 1)

def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n-1) + fibonacci(n-2)

def list_sum(a):
    if len(a) == 0:
        return 0
    return a[0] + list_sum(a[1:])

def search(a, low, high, key):
    if low > high:
        return -1

    mid = (low + high) // 2

    if a[mid] == key:
        return mid
    elif key < a[mid]:
        return search(a, low, mid-1, key)
    else:
        return search(a, mid+1, high, key)

def student(name, course="Python"):
    print("Name:", name)
    print("Course:", course)

def operation():
    global count
    count += 1
    local = 10
    print("Local Value:", local)
    print("Total Operations:", count)

while True:

    print("\n----- MENU -----")
    print("1. Factorial")
    print("2. Fibonacci")
    print("3. List Sum")
    print("4. Binary Search")
    print("5. Default and Keyword Arguments")
    print("6. Data Transformation")
    print("7. Exit")

    choice = input("Enter your choice: ")

    if not choice.isdigit():
        print("Invalid Choice")
        continue

    choice = int(choice)

    if choice == 1:
        n = int(input("Enter number: "))
        if n < 0:
            print("Enter positive number")
        else:
            print("Factorial:", factorial(n))
            operation()

    elif choice == 2:
        n = int(input("Enter terms: "))

        for i in range(n):
            print(fibonacci(i), end=" ")

        print()
        operation()

    elif choice == 3:
        a = list(map(int, input("Enter numbers: ").split()))

        print("List Sum:", list_sum(a))
        operation()

    elif choice == 4:
        a = list(map(int, input("Enter sorted numbers: ").split()))
        key = int(input("Enter number to search: "))

        result = search(a, 0, len(a)-1, key)

        if result == -1:
            print("Number Not Found")
        else:
            print("Number Found at Index:", result)

        operation()

    elif choice == 5:
        student("Rahul")
        student(name="Aman", course="Java")
        operation()

    elif choice == 6:
        a = list(map(int, input("Enter numbers: ").split()))

        clean = list(filter(lambda x: x >= 0, a))
        even = list(filter(lambda x: x % 2 == 0, clean))
        discount = list(map(lambda x: x * 0.9, even))
        square = list(map(lambda x: x * x, even))

        print("Original List:", a)
        print("Clean List:", clean)
        print("Even Numbers:", even)
        print("Discounted Values:", discount)
        print("Squared Values:", square)

        operation()

    elif choice == 7:
        print("Program Ended")
        break

    else:
        print("Invalid Choice")