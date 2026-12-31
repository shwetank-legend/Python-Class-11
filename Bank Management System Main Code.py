#Project Name: Bank Management System
# Language: Python
# Date: 23/12/2026

accounts ={'acc':[],'name':[],'bal':[]}
choice=1
# All Options
while choice!=0:
    print('\t\t',"✽"*26)
    print("\t\t###########  BANK MANAGEMENT SYSTEM ###########")
    print('\t\t',"✽"*26)
    print("\n1. CREATE NEW ACCOUNT ")
    print("\n2. DELETE ACCOUNT ")
    print("\n3. EDIT ACCOUNT ")
    print("\n4. DEPOSITE MONEY ")
    print("\n5. WITHDRAW MONEY ")
    print("\n6. CHECK BALANCE ")
    print("\n7. DISPLAY ALL ACCOUNTS  ")
    print("\n8. TRANSFER MONEY  ")
    print("\n0. EXIT")
    choice =int(input('\nEnter Your Choice:'))
# Creation of New Account
    if choice==1:
        print("\n--- CREATE NEW ACCOUNT ---")
        r=input("Enter Account Number: ")
        if len(r) != 10 or not r.isdigit():
            print('Account Number Must Contain Exactly 10 Digits!(NOT Alphabets!)')
        elif (r) in accounts['acc']:
            print('Accounts Already Exists!')
        else:
            name=input("Enter Account Holder Name:")
            try:
                p=float(input("Enter Initial Deposite:"))
                if p <0:
                    print("Initial Balance Can't be Negative!!")
                else:
                    accounts["acc"].append(r)
                    accounts["name"].append(name)
                    accounts["bal"].append(p)
                    print("Account Created Successfully!")
            except ValueError:
                print('Invalid Input! Please Enter Amount in Numbers!')
        input('Press any key...')
#Delete Account
    elif choice==2:
        print("\n--- ACCOUNT DELETION ---")
        r = input("Enter Account Number to delete: ")
        if r in accounts['acc']:
            i = accounts['acc'].index(r)
            print("Account Details:")
            print("Account Number:", accounts['acc'][i])
            print("Account Holder Name:", accounts['name'][i])
            print("Balance:", accounts['bal'][i])
            c = input("\nAre you sure you want to delete this Account? (Y/N): ")
            if c.lower() == 'y':
                accounts['acc'].pop(i)
                accounts['name'].pop(i)
                accounts['bal'].pop(i)
                print("Account deleted successfully!")
            else:
                print("Account operation cancelled!")
        else:
            print("Account not found!")
        input('Press Any Key...')
#Edit Account
    elif choice==3:
        print("\n--- EDIT ACCOUNT ---")
        e=input('Enter Account Number:')
        if e in accounts['acc']:
            i = accounts['acc'].index(e)
            print("Account Number:", accounts['acc'][i])
            print("Old Account holder name:", accounts['name'][i])
            accounts['name'][i] = input("Enter New Name: ")
            print("Account record updated successfully!")
        else:
            print("Account not found!")
        input('Press Any Key...')
# Deposite Money
    elif choice==4:
        print("\n--- DEPOSIT MONEY ---")
        z=input('Enter Account Number:')
        if z in accounts['acc']:
            acc= accounts['acc'].index(z)
            try:
                deposit=float(input('Enter Amount to Deposit: '))
                if deposit > 0:
                    accounts['bal'][acc] += deposit
                    print('Amount Deposited Successfully!')
                    print('Your Updated Balance:', accounts['bal'][acc])
                else:
                    print('Enter Valid Amount!')
            except ValueError:
                print('Invalid Input! Please Enter Amount in Numbers!')
        else:
            print('Account Not Found')
        input('Press any key...')
# Withdraw Money
    elif choice==5:
        print("\n--- WITHDRAW MONEY ---")
        k=input('Enter Account Number:')
        if k in accounts ['acc']:
            k= accounts['acc'].index(k)
            try:
                draw= float(input('Enter Ammount to Withdraw: '))
                if draw <= 0:
                    print('Enter Valid Ammount!')
                elif draw > accounts['bal'][k]:
                    print('Insufficient Balnce')
                    print('Your Available Balance:', accounts ['bal'][k])
                else:
                    accounts['bal'][k]-=draw
                    print('Please Collect Your Cash!')
                    print('Your Updated Balance:', accounts['bal'][k])
            except ValueError:
                print('Invalid Input! Please Enter Amount in Numbers!')
        else:
            print('Account not Found')
        input('Press any key...')
# Check Balance
    elif choice==6:
        print("\n--- CHECK BALANCE ---")
        r = input('Enter Your Account Number:')
        if r in accounts['acc']:
            i = accounts['acc'].index(r)
            print('Account Numer:',accounts['acc'][i])
            print('Account Holder Name:',accounts['name'][i])
            print('Account Balance:',accounts['bal'][i])
        else:
            print('Account Not Found!')
        input('Press any key...')
# Display All Accounts
    elif choice==7:        
        o= 12345678
        l=int(input('Enter Password:'))
        print("\n--- ALL ACCOUNTS ---")
        if l == o:
            if len(accounts['acc'])>0:
                for i in range(len(accounts['acc'])):
                    print( i+1,'.')
                    print('Account Numer:',accounts['acc'][i])
                    print('Account Holder Name:',accounts['name'][i])
                    print('Balance:',accounts['bal'][i])
            else:
                print('No Accounts Found!')
        else:
            print('Access Denied')
        input('Press any key...')
# Money Tranfer b/w Accounts            
    elif choice==8:
        print("\n--- TRANSFER MONEY ---")
        s=input("Enter Sender's Account Number:")
        r=input("Enter Receiver's Account Number:")
        if s in accounts['acc'] and r in accounts['acc']:
            if s == r:
                print("Can't Transfer Money to the Same Account")
            else:
                d = accounts['acc'].index(s)
                v = accounts['acc'].index(r)
                try:
                    a =float(input('Enter Amount to Transfer:'))
                    if a <= 0:
                        print("Enter Valid Amount!")
                    elif a > accounts['bal'][d]:
                        print("Insufficient Balance!")
                    else:
                        accounts['bal'][d] -= a
                        accounts['bal'][v] += a
                        print('Money Transferred Successfully!')
                        print("\n--- UPDATED ACCOUNT DETAILS ---")
                        print("Sender Account Number:",s)
                        print("Sender Name:", accounts['name'][d])
                        print("Remaining Balance:", accounts['bal'][d])
                        print('-------------------')
                        print("Receiver Account Number:", r)
                        print("Receiver Name:", accounts['name'][v])
                        print("Updated Balance:", accounts['bal'][v])
                except ValueError:
                    print('Invalid Input! Please Enter Amount in Numbers!')
        else:
            print("Sender or Receiver Account Not Found!")
        input('Press any key...')        
# Exit
    elif choice==0:
        print ("Thank You For Using Our Bank, PLease Visit Again...")
        break
    else:
        print(" Invalid Choice,Please Try Again!")
