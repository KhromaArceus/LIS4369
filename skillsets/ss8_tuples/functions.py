def get_requirements():
    print("Python Tuples")
    print("\nDeveloper: Hayden M. Therrell")
    print("\nProgram Requirements:\n"
          + "1. Tuples (Python data structure): *immutable* ordered sequence of elements.\n"
          + "2. Tuples cannot insert, update, delete. Can reassign entire tuple, but not individual terms.\n"
          + '3. Create tuple using parentheses (tuple): my_tuple1 = ("cherries", "apples", "bananas", "oranges")\n'
          + '4. Create tuple (packing), that is. without using parentheses: my_tuple2 = 1, 2, "three", "four"\n'
          + '5. Python tuple (unpacking), that is, assign values from tuple to sequence of variables: fruit1, fruit2, fruit3, fruit4 = my_tuple1\n'
          + "6. Create a python program that mirrors the following IPO format.\n")
    
def using_tuples():
    # Input:
    print("\nInput: Hard coded--no user input.")

    my_tuple1 = ("cherries", "apples", "bananas", "oranges")
    my_tuple2 = 1, 2, "three", "four"

    # Output
    print("\nOutput:")
    print("Print my_tuple1:")
    print(my_tuple1)

    print()

    print("Print my_tuple2:")
    print(my_tuple2)

    print()

    # Unpacking
    fruit1, fruit2, fruit3, fruit4 = my_tuple1
    print("Print my_tuple1 unpacking:")
    print(fruit1, fruit2, fruit3, fruit4)

    print()
    print("Print third element in my_tuple2:")
    print(my_tuple2[2])

    print()
    print("Print \"slide\" of my_tuple2 (second and third elements):")
    print(my_tuple1[1:3])

    print()
    print("Reassign my_tuple2 using parentheses.")
    my_tuple2 = (1, 2, 3, 4)
    print("Print my_tuple2:")
    print(my_tuple2)

    print()
    print("Reassing my_tuple2 using \"packing\" method (no parentheses).")
    my_tuple2 = 5, 6, 7, 8

    print("Print my_tuple2:")
    print(my_tuple2)

    print()
    print("Print number of elements in my_tuple1: " + str(len(my_tuple1)))

    print()
    print("Print type of my_tuple1: " + str(type(my_tuple1)))

    print()
    print("Delete my_tuple1:")
    del my_tuple1
