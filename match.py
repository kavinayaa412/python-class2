'''n=int(input("enter the number:"))
match (n%2==0):
      case(True):
         print("even")
      case(False):
        print("odd")


n=int(input("enter the number:"))
match(n):
    case m if m > 0:
       print("number is positive")
    case _ if n == 0:
        print("number is zero")
    case _ if n<0:
        print("number is negative")


n=int(input("first number="))
m=int(input("second number="))
operator=input("add or sub or multi or div")
match(operator):
    case "add":
        print(n+m)
    case("sub"):
        print(n-m)
    case("muli"):
         print(n*m)
    case("div"):
        print(n/m)


day=input("enter the day:")
match (day):
    case "monday":
        print("today is weekday")
    case "tuesday":
        print("today is weekday")
    case "wednesday":
        print("today is weekday")
    case "thursday":
        print("today is weekday")
    case "friday":
        print("today is weekday")
    case "saturday":
        print("today is weekend")
    case "sunday":
        print("today is weekend")


a=int(input("enter the marks:"))
match a:
    case m if m >= 90 and m <= 100:
        print("grade A")
    case m if m >= 80 and m < 90:
        print("grade B")
    case m if m >= 70 and m < 80:
        print("grade C")
    case m if m >= 60 and m < 70:
        print("grade D")
    case _ if a < 60:
        print("grade F")


month=int(input("enter the month number:"))
match month:
    case 1:
        print("january")
    case 2:
        print("february")
    case 3:
        print("march")
    case 4: 
        print("april")
    case 5:
        print("may")
    case 6:
        print("june")
    case 7:
        print("july")
    case 8:
        print("august")
    case 9:
        print("september")
    case 10:
        print("october")
    case 11:
        print("november")
    case 12:
        print("december")

age=int(input("enter the age:"))
match age:
    case a if a >= 0 and a < 13:
        print("child")
    case a if a >= 13 and a < 20:
        print("teenager")
    case a if a >= 20 and a < 60:
        print("adult")
    case _ if age >= 60:
        print("senior citizen")

    
alphabet=input("enter the alphabet:")
match alphabet: 
    case "a" | "e" | "i" | "o" | "u" | "A" | "E" | "I" | "O" | "U":
        print("vowel")
    case _:
        print("consonant")


signal=input("enter the signal color:")
match signal:
    case "red":
        print("stop")
    case "yellow":
        print("ready")
    case "green":
        print("go")




year=int(input("enter the year:"))
match year:
    case y if y % 4 == 0 :
        print("leap year")
    case _:
        print("not a leap year")



number=int(input("enter the number:"))
match number:
    case 1:
        print("one")
    case 2:
        print("two")
    case 3:
        print("three")
    case 4:
        print("four")
    case 5:
        print("five")
    case 6:
        print("six")
    case 7:
        print("seven")
    case 8:
         print("eight")
    case 9:
        print("nine")
    case 10:
        print("ten")
    case _:
        print("number out of range")

 

number=int(input("enter the number"))
match number:
    case 3 :
        print("this is the shape of triandle")
    case 4 :
        print("this the the shape of quadrilateral")
    case 5 :
        print("the shape is pentagon")
    case _ :
        print("not identified")

    
name=input("enter the name:")
password=int(input("enter the password:"))
match True:
    case a if name=="kavi" and password==1234 :
        print("correct")
    case _:
        print("incorrect")



   
a=int(input("enter the first number:"))
match a:
    case a if a%3==0 and a%5==0 :
        print("the number is divisible by both")
    case a if a%3==0:
        print("only divisible by 3")
    case a if a%5==0:
        print("only divisible by five")
    case _:
        print("not divisible by both")'''


number=int(input("enter the number:"))
match number:
    case a if a>0 and a%2==0:
        print("positive even")
    case a if a>0 and a%2!=0:
        print("positive odd")
    case a if a==0:
        print("zero")
    case _ :
        print("negative number")