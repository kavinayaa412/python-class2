email=input("enter your e mail:")
password=input("enter your password:")
if(email!=" " and password!=" "):
    if(email=="kavi@gmail,com"):
        if(password=="1234"):
            print("successful login")
        else:
            print("password invalid")
    else:
        print("email is invalid")
else:
    print("dont leave it empty")




account_balance=int(input("account balance:"))   
withdrawal_amount =int(input("withdrawal amount:"))
pin=int(input("pin"))
if(pin==1234):
    if(account_balance>=withdrawal_amount):
        if(withdrawal_amount%100==0):
            print("withdrawal success")
        else:
            print("invalid denomination")
    
    else:
        print("insufficient balance")
else:
    print("incorrect pin")




purchase_amount=int(input("purchase amount:"))
membership_card=input("do you have a membership card? (yes/no):")
if(membership_card=="yes"):
    if(purchase_amount>5000):
        print("you get a 20% discount")
        print(f"final price: {purchase_amount*0.8}")
    else:    
        print("you get a 10% discount")
        print(f"final price: {purchase_amount*0.9}")
elif(purchase_amount>2000):
    if(membership_card=="yes"):
        print("you get a 10% discount")
        print(f"final price: {purchase_amount*0.9}")
    else:
        print("you get a 5% discount")
        print(f"final price: {purchase_amount*0.95}")
else:
    print("you get no discount")
    print(f"final price: {purchase_amount}") 
    