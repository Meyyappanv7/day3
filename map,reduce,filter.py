#map
'''number=[1,2,3,4,5]'''
'''double=list(map(lambda x:x*2,number))
print(double)'''

#filter
'''even=list(filter(lambda x:x%2==0,number))
print(even)'''

#reduce

'''from functools import reduce
number=[1,2,3,4,5]
value=reduce(lambda x,y:x+y,number)
print(value)'''