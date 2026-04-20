import util2
def withdrawl():
    amount=input("Enter your amount to be withdraw : ")
    if amount.isdigit():
        amount=int(amount)
        if amount>util2.balance:
            print("Insufficient Balance")
        else:
            print(f"your amount Rs.{amount} have been successfuly withdraw")
            print("collect your amount")
            util2.transaction.append(f"Withdrawn : {amount}")
            util2.balance-=amount
    else:
        print("Inavalid Input amount")
    