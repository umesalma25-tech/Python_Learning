##########Prime number   1
# n = int(input("enter = "))
# i = 1
# c = 0
# while i <= n:
#     if n % i == 0:
#         c += 1
#         i += 1
#     else:
#         i += 1
# if c == 2:
#     print("Prime")
# else:
#     print('not prime')

#########Perfect number
# n = int(input('enter = '))
# i = 1
# s = 0
# while i < n:
#     if n % i == 0:
#         s += i
#         i += 1
#     else:
#         i += 1
# if s == n:
#     print('Perfect nummber is', n)
# else:
#     print('Not Perfect')

#####How many present in 100/100001/11901
# num = int(input("Enter = "))
# count = 0
# n = 1

# while n <= num:
#     i = 1
#     s = 0

#     while i < n:
#         if n % i == 0:
#             s += i
#         i += 1

#     if s == n:
#         print("Perfect number is", n)
#         count += 1

#     n += 1

# print("Total perfect numbers =", count)


#######Armstrong
# n = int(input("Enter number: "))

# a = n
# c = 0

# while n > 0:
#     last_digit = n % 10
#     c += 1
#     n = n//10

# b = c
# sum = 0
# n = a
# while n > 0:
#     last_digit = n % 10
#     sum = sum + last_digit**b
#     n = n // 10

# if sum == a:
#     print("Armstrong number")
# else:
#     print("Not Armstrong number")
    
 ####for how mny in 100/10000 
# n = int(input(""))
# i = 1
# count = 0

# while i <= n:
    
#     a = i 
#     c = 0
#     while a > 0:
#         l = a % 10
#         c += 1
#         a = a // 10
        
#     b = c
#     sum = 0
#     a = i
#     while a > 0:
#         l = a % 10
#         sum = sum + l** b
#         a = a // 10
        
#     if sum == i:
#         print(i)
#         count += 1
        
#     i += 1 
# print("Total", count) 


#Array rotationn from last position

    
