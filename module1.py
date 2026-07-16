import module
module.myfunc()
print(module.amount)


import module as m
m.myfunc()  

from module import amount, myfunc
print(amount)
myfunc()

from module import*
print(amount)
myfunc()
print(add(10,2))