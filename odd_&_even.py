from my_module import *

while True:
    choose = show_menu()
    if choose == "1":
        print(odd_even_numbers())

    elif choose == "2":
        print(show_odd_numbers())

    elif choose == "3":
        print(show_even_numbers())

    elif choose == "4":
        break

    else:
        print("Invalid number!!!")