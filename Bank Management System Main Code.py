#Project Name: Bank Management System
# Language: Python
# Date: 23/12/2026

accounts ={'acc. no.':[],'name':[],'bal':[]}
choice=1
while choice!=0:
    print('\t\t',"✽"*26)
    print("\t\t###########  BANK MANAGEMENT SYSTEM ###########")
    print('\t\t',"✽"*26)
    print("\n1. CREATE NEW ACCOUNT ")
    print("\n2. DEPOSITE MONEY ")
    print("\n3. WITHDRAW MONEY ")
    print("\n4. BALANCE INQUIRY ")
    print("\n5. DISPLAY ALL ACCOUNTS ")
    print("\n6. SHOW TRANSACTION HISTORY  ")
    print("\n0. EXIT")
    print('\t\t',"_"*26)
    choice =int(input('Enter Your Choice:'))
    if choice==1:
        r=int(input("Enter Account Number: "))
        name=input("Ente Account Holder Name:")
        per=int(input("Enter Initial Deposite:"))
        accounts["acc. no."].append(r)
        accounts["name"].append(name)
        accounts["bal"].append(per)
        print("#### Account Created Successfully! ####")
        input('Press any key...')
    elif choice==2:
        print('deposite money')
        input('Press any key...')
        

    elif choice==3:
        print ('Money Withdrawal ')
        input('Press any key...')


    elif choice==4:
        print("\n\n")
        print("*"*20,"BALANCE INQUIRY","*"*20)
        print(" "*20,"=================")
        r = int(input('Enter Your Account Number:'))
        for i in range(len(accounts['acc. no.'])):
            if accounts['acc. no.'][i]==r:
                print('Account Numer:',accounts['acc. no.'][i])
                print('Account Holder Name:',accounts['name'][i])
                print('Account Balance:',accounts['bal'][i])
        input('Press any key...')



    elif choice==5:
        print("\n\n")
        print("*"*20,"ALL ACCOUNTS","*"*20)
        print(" "*20,"=================")
        for i in range(len(accounts['acc. no.'])):
            print('Account Numer:',accounts['acc. no.'][i])
            print('Account Holder Name:',accounts['name'][i])
            print('Balance:',accounts['bal'][i])
        input('Press any key...')

    elif choice==6:
        print ('show transaction history ')
        input('Press any key...')
        
        
    elif choice==0:
        print ("Thank You For Using Our Bank, PLease Visit Again...")
        break
    else:
        print(" Invalid Choice,Please Try Again! ")
        
   
   
