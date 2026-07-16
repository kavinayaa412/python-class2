# from functools import reduce
# # nums=[23,12,3,25,67]
# # sum_result=reduce(lambda x,y:x+y ,nums)
# # print(sum_result)


# # nums=[23,12,3,25,67]
# # multiple_result=reduce(lambda x,y:x*y ,nums)
# # print(multiple_result)



# # words=["hi"," ","kavinayaa","!"]
# # result=reduce(lambda x,y:x+y,words)
# # print(result)


# # nums=[23,12,3,25,67]
# # large=reduce(lambda x,y:x if x>y else y ,nums)
# # print(large)


# # words=["hi"," ","kavinayaa","!"]
# # result=reduce(lambda x,y:x+ len(y) ,words ,0)
# # print(result)










# # nums=[10,21,32,34,12,8,7,9]
# # even_numbers=list(filter(lambda x:x%2==0,nums))
# # print(even_numbers)


# # nums=[10,21,32,34,12,8,7,9]
# # odd_numbers=list(filter(lambda x:x%2!=0,nums))
# # print(odd_numbers)

# # nums=[10,-21,-32,34,12,-8,7,9]
# # positive_numbers=list(filter(lambda x:x>0,nums))
# # print(positive_numbers)

# # nums=[10,-21,-32,34,12,-8,7,9]
# # negative_numbers=list(filter(lambda x:x<0,nums))
# # print(negative_numbers)

# # nums=[34,56,45,57,59]
# # greater_than=list(filter(lambda x:x>50,nums))
# # print(greater_than)









# from functools import reduce


# nums=[34,56,45,57,59]
# double_numbers=list(map(lambda x:x*2,nums))
# print(double_numbers)


# # a=["1","2","3","4","5"]
# # result=list(map(lambda x:int(x),a))
# # print(result)

# # b=["apple","banana","mango"]
# # result2=list(map(lambda x:x.upper(),b))
# # print(result2)

# # c=["cat","dog","fish"]
# # result3=list(map(lambda x:len(x),c))
# # print(result3)

# # d=[1,2,3,4,5]
# # result4=list(map(lambda x:x+10,d))
# # print(result4)


# a=[1,2,3,4,5]
# result5=list(map(lambda x:x**3,a))
# print(result5)


# b=["APPLE","BANANA","MANGO"]
# result6=list(map(lambda x:x.lower(),b))
# print(result6)


# nums =[1,2,3,4,5,32,77,87,90]
# result7=(reduce(lambda x,y: x if x < y else y,nums))
# print(result7)


# words=["hi"," ","kavinayaa","!"]
# from functools import reduce
# result8=(reduce(lambda x,y:x+""+y,words))
# print(result8)

# nums=[1,2,3,4,5]
# result9=list(filter(lambda x:x*3==0,nums))
# print(result9)


# strings=["hello","world","python","apple","orange"]
# v="aeiou"
# result10=list(filter(lambda x:x[0].lower() in v,strings))
# print(result10)

from functools import reduce
a=[1,2,3,4,5]
result=reduce(lambda x,y:x+y)
print(result)