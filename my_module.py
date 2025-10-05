def show_menu():
    print("menu\n"
          "1)enter 10 that you want \n"
          "2)show list of odd number\n"
          "3)show list of even number\n"
          "4)exit\n")

    option = input("enter your option: ")
    return option

odd_list = []
even_list = []

def odd_even_numbers():
    num = int(input("enter numbers: "))
    if num % 2 == 0:
        even_list.append(num)
        return even_list
    else:
        odd_list.append(num)
        return odd_list

def show_odd_numbers():
    return odd_list

def show_even_numbers():
    return even_list