from model import input_check
from view import print_main_menu, print_accaunt_menu, print_pay_menu, print_greeting, print_menu_menu, print_all_menu, print_basket_menu
from controller import login, registration

def main():
    print_greeting()
    print_main_menu()
    while True:
        action = input_check()
        if action == 0:
            break
        elif action == 1:
            while True:
                print_accaunt_menu()
                action = input_check()
                if action == 0:
                    print_main_menu()
                    break
                elif action == 1:
                    print(registration())
                elif action == 2:
                    print(login())
        elif action == 2:
            print_menu_menu()
            while True:
                action = input_check()
                if action == 0:
                    break
                elif action == 1:


main()

