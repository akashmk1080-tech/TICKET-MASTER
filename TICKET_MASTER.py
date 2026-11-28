#importing date and time to print date and time in ticket
from datetime import datetime 
now=datetime.now()
formatted=now.strftime("%Y %B %d-%I:%M%p")

#station names
stastion_names=["vajarahalli " ,"konanakunte cross", "banashankari","jayanagar","chickpete","majastic"]

#while loop
while True:
    ticket=0
    print("\n----------------- Please Enter valid information--------------------")
    print("\n  Select your 'Gender': \n    1)MALE\n    2)FEMALE ")
    choice=int(input("  Enter choice between(1 to 2): "))  
    if choice==1:
        while True:
            age=int(input(" Enter your 'AGE': "))
            if age<=5 and age>0:
                print("\nTicket is 'FREE'")
                break 
            elif age>=60 and age<=100: 
                stastion_name=(" 1.vajarahalli \n 2.konanakunte cross \n 3.banashankari \n 4.jayanagar\n 5.chickpete,\n 6.majastic")
                print(stastion_name)
                IN=int(input("\nSelect the current stastion number: "))
                OUT=int(input("Select the EXIT stastion number: "))
                DIF=abs(IN-OUT)
                if IN <=0:
                    print("Select stastion between (1 and 6)\n")
                elif OUT >6:
                    print("Select stastion between (1 and 6)\n")
                elif DIF==1:
                    ticket+=DIF*10
                    print(f"\n========WELCOME TO  TICKET MASTER=============\n{formatted}\n{stastion_names[IN-1]} >----> {stastion_names[OUT-1]}\n Due to 'SENIOR CITIZEN' 50% OFF\n Final Ticket price:{ticket/2} RS\n========ENJOY YOUR JOUNEY============ ")
                    break
                elif DIF==2:
                    ticket+=DIF*10
                    print(f"\n========WELCOME TO  TICKET MASTER=============\n{formatted}\n{stastion_names[IN-1]} >----> {stastion_names[OUT-1]}\n Due to 'SENIOR CITIZEN' 50% OFF\n Final Ticket price:{ticket/2} RS\n========ENJOY YOUR JOUNEY============ ")
                    break
                elif DIF==3:
                    ticket+=DIF*10
                    print(f"\n========WELCOME TO  TICKET MASTER=============\n{formatted}\n{stastion_names[IN-1]} >----> {stastion_names[OUT-1]}\n Due to 'SENIOR CITIZEN' 50% OFF\n Final Ticket price:{ticket/2} RS\n========ENJOY YOUR JOUNEY============ ")
                    break
                elif DIF==4:
                    ticket+=DIF*10
                    print(f"\n========WELCOME TO  TICKET MASTER=============\n{formatted}\n{stastion_names[IN-1]} >----> {stastion_names[OUT-1]}\n Due to 'SENIOR CITIZEN' 50% OFF\n Final Ticket price:{ticket/2} RS\n========ENJOY YOUR JOUNEY============ ")
                    break
                elif DIF==5:
                    ticket+=DIF*10
                    print(f"\n========WELCOME TO  TICKET MASTER=============\n{formatted}\n{stastion_names[IN-1]} >----> {stastion_names[OUT-1]}\n Due to 'SENIOR CITIZEN' 50% OFF\n Final Ticket price:{ticket/2} RS\n========ENJOY YOUR JOUNEY============ ")
                    break
            elif age>6 and age<60:
                stastion_name=(" 1.vajarahalli \n 2.konanakunte cross \n 3.banashankari \n 4.jayanagar\n 5.chickpete,\n 6.majastic")
                print(stastion_name)
                IN=int(input("Select the current stastion number: "))
                OUT=int(input("Select the EXIT stastion number: "))
                DIF=abs(IN-OUT)
                if IN <=0:
                    print("Select stastion between (1 and 6)")
                elif OUT >6:
                    print("Select stastion between (1 and 6)")
                elif DIF==1:
                    ticket+=DIF*10
                    print(f"\n========WELCOME TO  TICKET MASTER=============\n{formatted}\n{stastion_names[IN-1]} >----> {stastion_names[OUT-1]}\nTicket price: {ticket} RS\n*============Enjoy your journey!==============* ")
                    break
                elif DIF==2:
                    ticket+=DIF*10
                    print(f"\n========WELCOME TO  TICKET MASTER=============\n{formatted}\n{stastion_names[IN-1]} >----> {stastion_names[OUT-1]}\nTicket price: {ticket} RS\n*============Enjoy your journey!==============* ")
                    break
                elif DIF==3:
                    ticket+=DIF*10
                    print(f"\n========WELCOME TO  TICKET MASTER=============\n{formatted}\n{stastion_names[IN-1]} >----> {stastion_names[OUT-1]}\nTicket price: {ticket} RS\n*============Enjoy your journey!==============* ")
                    break
                elif DIF==4:
                    ticket+=DIF*10
                    print(f"\n========WELCOME TO  TICKET MASTER=============\n{formatted}\n{stastion_names[IN-1]} >----> {stastion_names[OUT-1]}\nTicket price: {ticket} RS\n*============Enjoy your journey!==============* ")
                    break
                elif DIF==5:
                    ticket+=DIF*10
                    print(f"\n========WELCOME TO  TICKET MASTER=============\n{formatted}\n{stastion_names[IN-1]} >----> {stastion_names[OUT-1]}\nTicket price: {ticket} RS\n*============Enjoy your journey!==============* ")
                    break
            else:
                print("Enter age between (1 to 100)\n")   
    elif choice==2:
        print("gender female")  
        while True:
            stastion_name=(" 1.vajarahalli \n 2.konanakunte cross \n 3.banashankari \n 4.jayanagar\n 5.chickpete,\n 6.majastic")
            print(stastion_name)
            IN=int(input("Select the current stastion number: "))
            OUT=int(input("Select the EXIT stastion number: "))
            DIF=abs(IN-OUT)
            if IN <=0:
                print("Select stastion between (1 and 6)")
            elif OUT >6:
                print("Select stastion between (1 and 6)")
            else:
                print(f"\n========WELCOME TO  TICKET MASTER=============\n{formatted}\n{stastion_names[IN-1]} >----> {stastion_names[OUT-1]}\nTicket price: 0 RS(FREE)\n*============Enjoy your journey!==============* ")
                break
            print(" ")
    else:
        print("Select your 'CHOICE' between (1 and 2)") 
        print(" ")
           