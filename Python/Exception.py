'''
Exceptions are runtime errors
Errors are of two types i.e. Syntax error and runtime error


For eg:
l = [2,3,4]
print(l[10])
'''

# a = 2
# b = 0
# print(a/b)

"""
Error handling:
    try:
        ....
        ....

    except:
        ...
        ...
    
    else:
        ...
        ...

    finally:
        ....
        ....
    
"""

# a=-10
# b=3
# res=a//b
# print(res)


# try:
#     res = 2/0
#     print(res)

# except Exception as e:
#     print(e)

# Useful in debugging


# y = [2,3,0,5]
# x = [10,20,30,40]

# try:
#     for i in range(len(x)):
#         res = x[i]/y[i]
#         print(res)
# except Exception as e:
#     print(e)


# for i in range(len(x)):
#     try:
#         for i in range(len(x)):
#             res = x[i]/y[i]
#             print(res)
#     except Exception as e:
#         print(e)
#     else:
#         print(res)


try:
    x = 2/1
except Exception as e:
    print(e)
else:
    print("Division success")
finally:
    print("It always executes")




