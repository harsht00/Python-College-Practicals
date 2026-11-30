def even(n):
    if n % 2 ==0:
     return n
num = [1,2,3,4]
r = list(filter(even,num))
print(r)