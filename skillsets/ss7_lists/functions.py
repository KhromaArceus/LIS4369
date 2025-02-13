def get_requirements():
    print("\Python Lists")
    print("\nDeveloper: Hayden M. Therrell")
    print("\nProgram Requirements:\n"
          + "1. Lists (Python data structure): mutable. ordered sequence of elements.\n"
          + "2. Lists are mutable/changeable--that is, you can insert, update, or delete.\n"
          + "3. Create list - using square brackets [list]: my_list = ['cherries', 'apples', 'bananas', 'oranges']\n"
          + "4. Create a program that mirrors the following IPO (input/process/output) format.\n"
          + "Note: user enters number of requested list elements, dynamically rendered below.\n")

def user_input():
    num = 0
    
    # Get user data
    print("Input:")
    num = int(input("Enter number of list elements: "))
    return num
    print() # Blank line

def using_lists(num):
    my_list = []

    for i in range(num):
        my_element = input("Please enter list element " + str(i + 1) + ": ")
        my_list.append(my_element)

    # Output:
    print("\nOutput:")
    print("Print my_list:")
    print(my_list)

    elem = input("\nPlease enter list element: ")
    pos = int(input("Please enter list *index* position: "))

    print("\nInsert element into specific position in my_list")
    my_list.insert(pos, elem)
    print(my_list)

    print("\nCount number of elements in list:")
    print(len(my_list))

    print("\nSort elements in list alphabetically:")
    my_list.sort()
    print(my_list)

    print("\nReverse list: ")
    my_list.reverse()
    print(my_list)

    print("\nRemove last list element: ")
    my_list.pop()
    print(my_list)

    print("\nDelete second element from list by *index* (Note: list is zero-bbased):")
    del my_list[1]
    print(my_list)

    print("\nDelete element from list by *value* (cherries):")
    my_list.remove('cherries')
    print(my_list)

    print("\nDelete all elements from list:")
    my_list.clear()
    print(my_list)