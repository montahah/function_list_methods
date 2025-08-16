from random import choice


def list_methods():
    print("\nList Methods")
    my_list = [10, 20, 30, 40, 50]
    my_str = ["10", "20", "30", "40", "50"]
    while True:
        print("\nCurrent List: ", my_list)
        print("1. Append")
        print("2. Extent")
        print("3. Insert")
        print("4. Remove")
        print("5. Pop")
        print("6. Index of Element")
        print("7. Count")

        print("\nPress 0 for Exit")

        choice = (input("Enter your choice: "))

        if choice == "1":
            num = int((input("Enter your number: ")))
            my_list.append(num)
        elif choice == "2":
            val = input("Enter your comma separated value: ").split(" ")
            my_list.extend(val)
        elif choice == "3":
            index1 = int(input("Index: "))
            val = input("Value: ")
            my_list.insert(index1, val)
        elif choice == "4":
            val = int(input("Enter value to remove: "))
            my_list.remove(val)
        elif choice == "5":
            print(my_list.pop())
        elif choice == "6":
            val = int(input("Find index of: "))
            print(f"Index: {my_list.index(val)}")
        elif choice == "7":
            val = input("Count of: ")
            print("Count: ", my_list.count(val))

        elif choice == "0":
            break

list_methods()
