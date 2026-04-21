import util2
def deposit_money():
    amount=input("Enter amount to be deposit ")
    if amount.isdigit():
        amount=int(amount)
        if amount>0:
            util2.balance +=amount
            print(f"amount Rs.{amount} deposited successfully")
            util2.transaction.append(f"Deposited : Rs.{amount}")
        else:
            print("Amount must be greater than 0")
    else:
        print("Invalid Input amount")
        