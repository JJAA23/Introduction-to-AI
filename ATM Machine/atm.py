print("You wal up to the ATM Machine. It Reads: Enter PIN.")
pin = int(input("Enter a PIN Number: "))

if pin == 6767:
    print(" You have entered the correct PIN, you are now inside your account. You have 67$ currently")
    amount = int(input("How mcuh would you like to withdraw?"))
    if amount >= 67:
        print("Thats more than what you currently have")
        if amount >= 0:
            print("You have withdrew " + amount + "form your account. Cya" )
else:
    print("You have entered the incorrect PIN.")
    
