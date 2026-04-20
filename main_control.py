from deposit import deposit_money
from withdraw import withdrawl
from statement import show_statement
from display_balance import show_balance
import util2

def machine():
    pin=int(input("Enter Your Pin: "))
    if pin!=util2.PIN:
        print("Access Denied ")
        return
    else:
        while True:
            print("------ATM-------")
            print("1. Display your balance")
            print("2. Cash withdrawl")
            print("3. Deposit Money")
            print("4. Mini statement")
            print("5. Exit")
            choice=input("Enter your choice : ")
            if choice.isdigit():
                choice=int(choice)
                if choice==1:
                    show_balance()
                elif choice==2:
                    withdrawl()
                elif choice==3:
                    deposit_money()
                elif choice==4:
                    show_statement()
                elif choice==5:
                    print("Thankyou")
                    break
            else:
                print("Invalid Choice")
machine()
            
        

