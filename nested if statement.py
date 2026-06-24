a=input("name:")
if(a=="kavinayaa"):
    b=input("password:")
    if(b=="light"):
        print("login sucessful")
    else:
        print("wrong password")
else:
    print("wrong name")




a=input("PIN")
if(a==123):
    b=input("amount for withdrawal:")
    if(a>=20000):
        print("insufficient balance")
    else:
        print("sucess")
else:
    print("incorrect PIN")
