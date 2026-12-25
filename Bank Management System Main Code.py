#Project Name: Bank Management System
# Language: Python
# Date: 23/12/2026

accounts ={'acc':[],'name':[],'bal':[]}
choice=1
while choice!=0:
    print('\t\t',"✽"*26)
    print("\t\t###########  BANK MANAGEMENT SYSTEM ###########")
    print('\t\t',"✽"*26)
    print("\n1. CREATE NEW ACCOUNT ")
    print("\n2. DEPOSITE MONEY ")
    print("\n3. WITHDRAW MONEY ")
    print("\n4. CHECK BALANCE ")
    print("\n5. DISPLAY ALL ACCOUNTS ")
    print("\n6. SHOW TRANSACTION HISTORY  ")
    print("\n0. EXIT")
    choice =int(input('Enter Your Choice:'))
    if choice==1:
        print("\n--- CREATE NEW ACCOUNT ---")
        r=int(input("Enter Account Number: "))        
        name=input("Ente Account Holder Name:")
        p=float(input("Enter Initial Deposite:"))
        
        accounts["acc"].append(r)
        accounts["name"].append(name)
        accounts["bal"].append(p)
        print("#### Account Created Successfully! ####")
        input('Press any key...')
    elif choice==2:
        print("\n--- DEPOSIT MONEY ---")
        acc=int(input('Enter Account Number:'))
        if acc in accounts['acc']:
            acc= accounts['acc'].index(acc)
            deposit=float(input('Enter Amount to Deposit: '))
            if deposit > 0:
                accounts['bal'][acc] += deposit
                print('Amount Deposited Successfully!')
                print('Your Updated Balance:', accounts['bal'][acc])
            else:
                print('Enter Valid Amount!')
        else:
            print('Account Not Found')
        input('Press any key...')
    elif choice==3:
        print("\n--- WITHDRAW MONEY ---")
        k=int(input('Enter Account Number:'))
        if k in accounts ['acc']:
            k= accounts['acc'].index(k)
            draw= float(input('Enter Ammount to Deposite: '))
            if draw > 0:
                accounts['bal'][k]-=draw
                print('Please Collect Your Cash!')
                print('Your Updated Balance:', accounts['bal'][k])
            else:
                print('Insufficient Balance!')
        else:
            print('Account not Found')
        input('Press any key...')
    elif choice==4:
        print("\n--- CHECK BALANCE ---")
        r = int(input('Enter Your Account Number:'))
        for i in range(len(accounts['acc'])):
            if accounts['acc'][i]==r:
                print('Account Numer:',accounts['acc'][i])
                print('Account Holder Name:',accounts['name'][i])
                print('Account Balance:',accounts['bal'][i])
        input('Press any key...')
    elif choice==5:        
        o=12345678
        l=int(input('Enter Password:'))
        print("\n--- ALL ACCOUNTS ---")
        if l == o:
            for i in range(len(accounts['acc'])):
                print('Account Numer:',accounts['acc'][i])
                print('Account Holder Name:',accounts['name'][i])
                print('Balance:',accounts['bal'][i])
            input('Press any key...')
        else:
            print('Access Denied')
            
    elif choice==6:
        print('Transaction History')
        input('Press any key...')
        
        
    elif choice==0:
        print ("Thank You For Using Our Bank, PLease Visit Again...")
        break
    else:
        print(" Invalid Choice,Please Try Again! ")
        
   
   
