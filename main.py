import standard
import programmer
import scientific
import converter

def main():
    while True:
        print("choice your mode :")
        print("1. standard mode")
        print("2. programmer mode")
        print("3. scientific mode")
        print("4. converter mode")
        print("5. exit")
        choice= input("enter your choice: ")
        if choice=="1":
            standard.main_menu()
        elif choice=="2":
            programmer.main_menu()
        elif choice=="3":
            scientific.main_menu()
        elif choice=="4":
            converter.main_menu()
        elif choice=="5":
            print("see u later ._.")
            break
        else:
            print("try again and pleas choice from 1 to 5 :")

main()




