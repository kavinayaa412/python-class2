'''a=input().lower()
if(a=="kavi"):
    print("uppercase")
else:
    print("not eligible to vote")
'''



# a=10
# def function():
#      global a
#      a=5
#      print(a)
#   myfunction()
# print(a)
    
# a=13
# def function():
#     global a
#     a=a+5
#     print(a)
# function()


# n=20
# if(n%2!=0):
#     print("Weird")
# elif(n%2==0):
#     if(n>2 and n<5):
#         print("Not Weird")
#     elif(n>6 and n<20):
#         print("Weird")
#     elif(n>=20):
#         print("Not Weird")



# import random
# from collections import Counter

# print(random.randint(3,5))
# print(random.random())

# print(random.uniform(3,6))

# mylist=[2,4,3,5,3,2,1]
# print(random.choice(mylist))

# random.shuffle(mylist)
# print(mylist)


# nums=[3,3,2,3,1,2,2,2,2,1,1,6,6,5]
# c=Counter(nums)
# print(c)

# a=[3,5,34,2,12]
# print(random.sample(a,2))


# names=["kavi","pavi","ravi"]





# import random
# from collections import Counter


# print(random.randint(2,7))
# print(random.random())
# print(random.uniform(2,5))


# mylist=[1,4,32,45,6,8]
# print(random.choice(mylist))
# random.shuffle(mylist)
# print(mylist)

# a=[3,2,4,56,65,4,5,3]
# print(random.sample(a,5))

# s=["1","2","3"]
# value=random.choices(s,k=2)
# print(value)


# h=[1,1,2,2,3]
# value2=Counter(h)
# print(value2)



# import turtle
# import random
# import math
# import colorsys

# def main():
#     screen = turtle.Screen()
#     screen.setup(width=800, height=800)
#     screen.bgcolor("black")
#     screen.title("Colorful Spiral Pattern")
#     screen.tracer(300)
#     swarm_size = 300
#     particles = []


#     for _ in range(swarm_size):
#         p=turtle.Turtle(shape="circle")
#         p.speed(0)
#         p.penup()
#         p.shapesize(0.2)
#         angle=random.uniform(0,2*math.pi)
#         dist=random.uniform(50,300)
#         p.goto(dist*math.cos(angle),dist*math.sin(angle))
#         particles.append(p)



#     for frame in range(500):
#         for i,p in enumerate(particles):
#             x,y=p.position()





# import turtle
# import random
# import math
# import colorsys


# def main():
#     screen = turtle.Screen()
#     screen.setup(width=800, height=800)
#     screen.bgcolor("black")
#     screen.title("Nebula Heart")
#     screen.tracer(0)
#     screen.colormode(1.0)

#     swarm_size = 300
#     particles = []

#     # Create particles
#     for _ in range(swarm_size):
#         p = turtle.Turtle(shape="circle")
#         p.hideturtle()
#         p.penup()
#         p.speed(0)
#         p.shapesize(0.25)

#         angle = random.uniform(0, 2 * math.pi)
#         dist = random.uniform(50, 300)

#         x = dist * math.cos(angle)
#         y = dist * math.sin(angle)

#         p.goto(x, y)
#         p.showturtle()
#         particles.append(p)

#     # Animation
#     for frame in range(700):
#         for i, p in enumerate(particles):
#             x, y = p.position()

#             angle = math.atan2(y, x)
#             radius = math.sqrt(x * x + y * y)

#             # Spiral movement
#             angle += 0.08
#             radius *= 0.996

#             # Heart attraction
#             hx = 16 * math.sin(angle) ** 3
#             hy = (
#                 13 * math.cos(angle)
#                 - 5 * math.cos(2 * angle)
#                 - 2 * math.cos(3 * angle)
#                 - math.cos(4 * angle)
#             )

#             hx *= 10
#             hy *= 10

#             nx = radius * math.cos(angle)
#             ny = radius * math.sin(angle)

#             nx = nx * 0.96 + hx * 0.04
#             ny = ny * 0.96 + hy * 0.04

#             p.goto(nx, ny)

#             hue = (frame / 250 + i / swarm_size) % 1.0
#             r, g, b = colorsys.hsv_to_rgb(hue, 1, 1)
#             p.color(r, g, b)

#         screen.update()

#     turtle.done()


# if __name__ == "__main__":
#     main()
           

a="I am the beginner of the Python Program"
# print(len(a))
# print(a.upper())
# print(a.lower())
# print(a.replace('beginner','pro'))
# print(a.find('P'))
# print(a.title())
#print(a.isalpha())


# a=input("how is the climate?")
# if(a=="hot day"):
#     print("drint more water and be hydrated")
# elif(a=="cold day"):
#     print("wear the warm clothes ")
# else:
#     print("it is good and lovely day")



# a=1000000
# good_credit=True
# if good_credit:
#     print(f" the down paymment ${a*0.1}")
# else:
#     print(f"the downpamet is $ {a*0.2}")


# income=int(input("enter the income  "))
# credit=int(input("enter the amount of balance  "))
# if income>100000 and credit>1000000000 :
#     print("youe are elegible for the loan")
# else:
#     print("you are not elegible for the loan")


# w=int(input("enter the weight  "))
# convert=input("k or p   ")
# if convert=="K" or "k":
#     print(w/0.45)
# else:
#     print(w/0.45)


# i=0
# while i<5:
#    print(i)
#    i= i+1


# i=0
# while(i<3):
#     g=int(input("guess:"))
#     i+=1
#     if(g==9):
#       print("you won")
#       break
# else:
#       print("you lost")


# command=""
# while command.lower()!="quit":
#     command=input(">").lower()
#     if command=="start":
#         print("lets goooo")
#     elif command=="":
#         print("")


# numbers=[2,4,5,4,44,4,4,2,2,3,1,1,3,2,5,7]
# unique=[]
# for i in numbers:
#     if i not in unique:
#         unique.append(i)
# print(unique)


# for i in range(1,6):
#     print(i," - " ,i*i)


# fruits=["apple","orange","kiwi","pinneapple"]
# for i , fruit in enumerate(fruits):
#     print(i,fruit)

a=[5,4,3,6,2,9,7,5]

