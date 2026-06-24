'''a="megana dies"
if(a=="megana dies"):
    print("suriya will meet riya")
else:
    print("he will not meet riya")

    
o=int(input("mark"))
if(o>=35):
    print("pass")
else:
    print("fail")


income=int(input("income:"))
if(income>7000):
    print("scolarship is availabe")
else:
    print("sc]colarship is not available")


a=int(input("number:"))
if(a%3==0):
    print("number is divisible by 3")
elif(a%5==0):
    print("divisible by 5")
elif(a%3==0 and a%5==0):
    print(" both")
else:
    print("not both")


a=int(input("number"))
b=int(input("number"))
c=input("operator")
if(c=="add"):
    print(a+b)
elif(c=="sub"):
    print(a-b)
elif(c=="muliple"):
    print(a*b)
elif(c=="div"):
    print(a/b)


a=int(input("percentage:"))
if(a>70):
   s=input("name:")
   d=input("department")
   f=input("location")
   print("you are eligeble")
else:
    print("not eligeble")


salary=int(input("salary:"))
age=int(input("age:"))
if(salary>=2000 or age<=25):
    loan=int(input("amount:"))
    if(loan<=50000):
        print("eligible")
    else:
        print("not eligible")


a=int(input("first sub:"))
b=int(input("2nd sub"))
c=int(input("3rd sub"))
d=int(input("4th sub"))
e=a+b+c+d
print(e)
f=(e/4)
print(f)
if(f<35):
    print("additional class is required")
else:
    print("you can go")
 
a=int(input("Enter a number: "))
b=int(input("Enter another number: "))
c=int(input("Enter a third number: "))
if(a==b==c):
    print("triangle is equilateral")
elif(a==b or b==c or a==c):
    print("triangle is isosceles")
else:
    print("triangle is scalene")'''



#print("hello world")
#name=input("enter you name:")
#print("oh,nice to meet you,",name)
'''
a=3
b=12
c=a+b
print(c)'''

#variables
'''
a="kavi"      #string(str) only letters which will be within the doble qutes
b=23         #integer (int) only numbers no decimil points without double quotes it so the it will be consider as string
c=34.3        # float (float) decimil point will be there
d=True   '''       #bolleam(bool) only true or false first letter in caps

#print(a + "  hi how are you?" )

'''
print("welcome to the kavi tea shop taste the worlds best tea!")
name=(input("enter you name:"))
q=int(input("enter the quantity:"))
order=(input("enter the order :"))
p=float(input("amount:"))
d=bool(input("availability of discount:"))

if(d==True):
  print()
else:
   p*q

print()
'''


a="anand"
b=15
c=2021
print("dear",a)
print("you have",b,"days of leave balance for this year","(",a,")")