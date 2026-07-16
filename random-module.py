import random
from collections import Counter

print(random.randint(3,5))
print(random.random())
print(random.uniform(2,7))



mylist=[1,4,34,6,5]
print(random.choice(mylist))

random.shuffle(mylist)
print(mylist)

print(random.sample(mylist,3))

nums=[2,2,3,3,4,4,5,5,5,5,5,6,6]
result=Counter(nums)
print(result)

names=["kavi","ravi","pavi"]
result2=random.choices(names,k=2)
print(result2)