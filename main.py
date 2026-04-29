from atm_function import *
while True:
    print("\n---ATM MENU---")
    print("1.Check Balance")
    print("2.Deposit")
    print("3.Withdraw")
    print("4.Transaction History")
    print("5.Exit")
    
    choice= input("Enter your choice:")
    
    if choice=="1":
        check_balance()
    elif choice=="2":
        deposit()
    elif choice=="3":
        withdraw()
    elif choice=="4":
        show_transactions()
    elif choice=="5":
        print("thank you!!🙏🏻")
        break
    else:
        print("Invalid choice🙄")
    