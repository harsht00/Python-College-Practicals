# def decorator(func):
#    def wrapper(): 
#     print("Transaction initiated")
#     func()
#     print("Transaction complete")
#    return wrapper

# @decorator
# def hello():
#  print("Hello")
# hello()
   

# def decorator(login_required):
#     def wrapper():
#         print("checking login..")
#         login_required()
#         print("logout successful")
#     return wrapper

# @decorator
# def dashboard():
#     print("welcome to dashboard") 

# dashboard()

# def creater1():
#     i = 1
#     while i <=5:
#         yield i
#         i += 1
# print(creater1())
# x = creater1()
# print(list(x))        

def count_up_to(n):
  count = 1
  while count <= n:
    yield count
    count += 1
 
for num in count_up_to(5):
  print(num)