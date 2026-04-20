import util2
def show_statement():
    if len(util2.transaction)==0:
        print("NO TRANSACTION YET!")
    else:
        print("-----Transactions------")
        for a in util2.transaction:
            print(a)
