'''my_list=[1,2,3,4,5]
for i in my_list:
    print(i)'''

'''
a=[1,2,3,4,5]
for i in a:
    if i%2==0:
        print(i)'''


'''
a=[1,2,3,4,5]
for i in a:
    if i%2!=0:
        print(i)
'''
'''
sum=0
a=[1,2,3,4,5]
for i in a:
    sum=sum+i
print(sum)'''

'''a=[1,2,3,4,5]
w=max(a)
print(w)



a=[1,2,3,4,5]
w=min(a)
print(w)'''


count=0
a=[1,2,-3,4,-7,8,3,1,-5]
for i in a:
    if i>0:
      count=count+1
print(count)

count=0
u=[1,2,-3,4,-7,8,3,1,5]
for i in u:
    if i<0:
        count=count+1
print(count)


reverse=""
a=[1,2,3,4,5]
for i in a:
    reverse=str(i)+reverse
print(reverse)


oddcount=0
evencount=0
a=[1,2,3,4,5]
for i in a:
    if i%2==0:
        evencount=evencount+1
    else:
        oddcount=oddcount+1
print("Even count:", evencount)
print("Odd count:", oddcount)

a=[1,2,3,4,5]
print(a[0])
print(a[1])
print(a[2])
print(a[3])
print(a[4])

a=[1,-2,-3,4,-5]
for i in range(len(a)):
    if a[i]<0:
        a[i]=0
print(a)


a=[1,2,3,4,5,45,67,89,90]
for i in a:
    if i > 50:
        print(i)


a=[1,2,3,4,5]
for i in range(len(a)):
    a[i]=a[i]*a[i]
print(a)


a=[1,2,3,4,5,5,4,2]
dublicates=[]
for i in a:
    if a.count(i)>1 and i not in dublicates:
        dublicates.append(i)
print(dublicates)


a=[1,2,3,4,5,50,65,76,78,43]
for i in a:
    if i==50:
       break
    print(i)

count=0
a=[1,2,3,4,5,50,65,76,78,43]
for i in a:   
    if i%5==0:
       count=count+1
print(count)

sum=0
a=[1,2,3,4,5,50,65,76,78,43]
for i in a:
    if i%2==0:
        sum=sum+i
print(sum)
