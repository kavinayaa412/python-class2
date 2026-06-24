a=int(input("number:"))
if(a>0):
    print("the number is positive")
elif(a==0):
    print("the number is zero")
else:
    print("the number is negative")


'''
a=[1,2,3,4,5]
for i in a:
    if i%2==0:
        print(i)'''




a=int(input("number:"))
if(a%2==0):
    print("the number is divisible by 2")
elif(a%3==0):
    print("the number is divisible by 3")
elif(a%2==0 and a%3==0):
    print("the number is divisible by both")
else:
    print("not divisible")

a=int(input("number:"))
b=int(input("number:"))
c=input("add or sun or multiple or divide")
if(c=="add"):
      print(a+b)
elif(c=="sub"):
     print(a-b)
elif(c=="multiple"):
    print(a*b)
elif(c=="divide"):
    print(a/b)



a=int(input("units:"))
if(a>0 and a<100):
      print(a*5)
elif(a>101 and a<200):
    print(a*7)
elif(a>200):
    print(a*10)
    
