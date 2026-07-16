nums=[1,2,3,4,5]
double_numbers=list(map(lambda x:x*2,nums))
print(double_numbers)


nums=[1,2,3,4,5]
square_numbers=list(map(lambda x:x*x,nums))
print(square_numbers)



a=["10","20","30","40"]
result=list(map(lambda x:int(x),a))
print(result)


b=["john","alice","bob"]
result2=list(map(lambda x:x.upper(),b))
print(result2)


c=["apple","banana","kiwi"]
result3=list(map(lambda x:len(x),c))
print(result3)

nums=[1,2,3,4,5,6]
even_numbers=list(filter(lambda x:x%2==0,nums))
print(even_numbers)


nums3=[1,2,3,4,5,6]
odd_numbers=list(filter(lambda x:x%2!=0,nums3))
print(odd_numbers)


c=[-5,-2,0,8,3]
positive_numbers=list(filter(lambda x:x>0,c))
print(positive_numbers)


words=["cat","dog","elephant","tiger"]
result=list(filter(lambda x:len(x)>3,words))
print(result)

strings6="programming"
result10=list(filter(lambda x:x in "aeiou",strings6))
print(result10)

from functools import reduce
nums=[1,2,3,4,5]
result=reduce(lambda x,y:x+y,nums)
print(result)


nums=[1,2,3,4,5]
result=reduce(lambda x,y:x*y,nums)
print(result)                                                                                                                                                                                                                                                                                                                                                                                                


a=[4,10,7,25,3]
result=reduce(lambda x,y:max(x,y),a)
print(result)


a=[4,10,7,25,3]
result=reduce(lambda x,y:min(x,y),a)
print(result)


words=["python"," is"," awesome","!"]
result8=(reduce(lambda x,y:x+""+y,words))
print(result8)


s=[1,2,3,4,5,6]
result9=list((map(lambda x:x*x,filter(lambda x:x%2==0,s))))
print(result9)



p=[1,2,3,4,5,6]
result0=(reduce(lambda x,y:x+y,filter(lambda x:x%2==0,p)))
print(result0)


words=["cat","apple","dog","banana"]
result9=list(filter(lambda x:len(x)>3,words))
print(result9)

nums22=[1,2,3,4,5,6]
result99=(reduce(lambda x,y:x+y,map(lambda x:x*3,filter(lambda x:x%2!=0,nums22))))
print(result99)



nums=[1,2,3,4,5,6]
result8=(reduce(lambda x,y:x+y,map(lambda x:x**3,filter(lambda x:x%2==0,nums))))
print(result8)
