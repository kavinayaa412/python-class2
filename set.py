'''a={1,2,3,4,56,7,54,43}
b={1,2,4,90,65,44,89.6}
c=a.intersection(b)
print(c)
'''



f="hello , how are you ?"
replace=f.replace(","," ").replace("?"," ")
unique=set(replace.split())
print(unique)



'''
nums=[5,5,7]
def even_subset(nums):
    total=sum(nums)
    if total%2==0:
        return nums
     odd=[]
    for i in nums:
        if i%2!=0:
            odd.append(i)
    if len(odd)==0:
        return[]
    smallest=min(odd)
    result=nums.copy()
    result.remove(smallest)
    return result
print(even_subset(nums))



#5
set1={1,5,8}
set2={1,2,3}
def set_equal(set1,set2):
    return set1==set2
print(set_equal(set1,set2))'''



#14
set1={23,45,22,56}
set2={23,45,22,56,21,32,11}
print(set1.issubset(set2))


#6
set1={21,23,33,24}
set2={21,34,23,21}
set3={21,34,35,56}
print(set1.intersection(set2,set3))

#7
set1={1,2,5,7,6}
set2={1,2}
set3={4}
result =set1.difference(set2,set3)


#9
set1={1,2,3,4}
set2={3,4,5,6}
result=set1.symmetric_difference(set2)
print(result)

#8
sets=[{1,2,3},{2,3,4},{2,3}]
print(set.intersection(*set))


#15
set=[{1,2},{2,3},{3,4}]
result=set[0]-set[1]-set[2]
print(result)