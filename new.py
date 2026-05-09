# n = int(input("Enter Number= "))
# s = 0
# i = 1
# while i < n:
#     if n % i == 0:
#         print
#         s += i
#         i += 1
#     else:
#         i += 1
# print(s)
# if s==n:
#     print("Perfect")
# else:
#     print("Not Perfect")  ##Perfect Number



# n = int(input("Enter Number = "))
# c = 0
# i = 1
# while i <= n:
#     if n % i == 0:
#         c += 1
#         i += 1
#     else:
#         i += 1
# if c == 2:
#     print("Prime") ##Prime number 


# n = int(input("Enter number= "))
# i = 1
# while i <= n:
#     j = 1
#     while j <= i:
#         print("*", end="")
#         j += 1
#     n += 1
#     print()
#     i += 2
# n = n - 3
# while n >= 1:
#     c = 1
#     while c <= n:
#         print("*", end="")
#         c += 1
#     print()
#     n = n - 2  ##Chanchal

# n = 7
# i = 1
# while i <= n:
#     print("*", end=" ")
#     i += 1
    
# print()
# i = 1
# while i <= 2:
#     print("","*","   ",end="")
#     i += 1  
      
# print()
# i = 1
# while i <= 2:
#     print(" ","*","",end="")
#     i += 1  
# print()
# print("   ","*")
# # print()
# i = 1
# while i <= 2:
#     print(" ","*","",end="")
#     i += 1
    
# print()
# i = 1
# while i <= 2:
#     print("","*","   ",end="")
#     i += 1
    
# print()
# i = 1
# while i <= n:
#     print("*", end=" ")
#     i += 1
# print()   #for 5 number




# n = int(input("Enter number = "))
# x = int(input("Enter Number= "))
# i = 1
# sum = 0
# while i <= n:
#     sum = ((x ** i/i)+sum)
#     i += 1
# print(sum) ##Rakhiii


# n = int(input("Enter number of total students = "))
# a = int(input("Enter number of students who has completed their full homework = "))
# b = int(input("Enter the number of students who has completed half homework = "))

# if a == 1 and b == 99:
#     print(99)
# else:
#     for1 = 2 * a + b
#     for2 = a + (b // 2)
    
#     if n % 2 != 0:
#         if for1 > n:
#             print(for2)
#         else:
#             print(for1)
#     else:
#         if for1 > for2:
#             if for1 < n:
#                 print(for1)
#             else:
#                 if for2 < n:
#                     print(for2)
#         else:
#             print(for2)
            
# n = int(input("Enter number of total students = "))
# a = int(input("Enter number of students who has completed their full homework = "))
# b = int(input("Enter the number of students who has completed half homework = "))

# for1 = 2 * a + b
# for2 = a + (b // 2)

# if n % 2 != 0:
#     if for1 > n:
#         print(for2)
#     else:
#         print(for1)
# else:
#     if for1 > for2:
#         if for1 < n:
#             print(for1)
#         else:
#             print(b)
#     else:
#         print(for2)   #THis feels rightt

    
# n = int(input("Enter Number = "))
# c = 0
# num = 1

# while num <= n:
#     s = 0
#     i = 1

#     while i < num:
#         if num % i == 0:
#             s += i
        
#         i += 1

#     if s == num:
#         print(num, "is a Perfect Number")
#         c += 1

#     num += 1

# print("Total Perfect Numbers =", c)
    



# n = int(input("ENter number= "))
# i = 1
# while i <= n:
#     j = 1
#     while j <= i:
#         print(j , end="")
#         j += 1
#     j = j - 1
#     while j <= 1:
#         print(j)
#         j += 1
#     print("")
#     i += 1##Minakshi

# n = int(input("Enter number = "))
# i = 1
# num = 1
# while i <= n:
#     k = 1
#     while k <= i:
#         print(num, end="")
#         k += 1
#         num += 1
#     print("")
#     i += 1 ##MInakshi

# n = int(input("Enter Number= "))
# i = 1
# # k = 1

# while i <= n:
#     j = i
#     while j <= n:
#         print("*", end="")
#         j += 1
#     print()
#     i +=  ##Minakshi


# n = int(input("ENter number = "))
# i = 1
# while i <= 2:
#     j = 1
#     while j <= i:
#         print("*", end="")
#         j += 1
#     print()
#     i += 1
# m = n - 3
# i = 1
# k = 1
# while i <= m:
#     print("*",end="")
#     j = 1
#     while j <= k:
#         print(" ", end="")
#         j += 1
#     k += 1
#     print("*", end="")
#     print()
#     i += 1
# s = 0
# n = n - s
# while n >= 1:
#     print("*",end="")
#     n = n - 1

# n = int(input("Enter Number= "))
# a = int(input("Enter Number = "))
# b = int(input("ENter Number = "))
# c = int(input("Enter Number= "))
# if a > b:
#     if a > c:
#         if b > c:
#             max1 = a
#             max2 = b
#             max3 = c
#             i = 4
#         else:
#             max1 = a
#             max2 = c
#             max3 = b
#             i = 4
#     else:
#         max1 = c
#         max2 = a 
#         max3 = b
#         i = 4
# elif b > c:
#     if a > c:
#         max1 = b
#         max2 = a 
#         max3 = c
#         i = 4
#     else:
#         max1 = b
#         max2 = c
#         max2 = a
#         i = 4
# else:
#     max1 = c 
#     max2 = b
#     max3 = a
#     i = 4
# while i <= n:
#     d = int(input("enter number= "))
#     if d > max1:
#         max3 = max2
#         max2 = max1
#         max1 = d
        
#     elif d > max2:
#         max3 = max2
#         max2 = d
        
#     elif d > max1:
#         max3 = d
    
#     i += 1
# print(max3)


# n = int(input("Enter "))
# a = int(input("Enter "))

# i = 2
# while i <= n:
#     b = int(input("Enter "))
#     # c = a % b
#     # hcf = a
#     while b != 0:
#         hcf = a % b
#         a = b
#         b = hcf
#     hcf = a
#     i += 1
# print(hcf) ##Chanchal



# n = int(input("Enter number: "))

# a = n
# b = len(str(n))

# sum = 0

# while n > 0:
#     last_digit = n % 10
#     sum = sum + last_digit**b
#     n = n // 10

# if sum == a:
#     print("Armstrong number")
# else:
#     print("Not Armstrong number")


# i = 1
# while i <= 2:
#     s = ' '
#     print(s,"*",s,end=" ")
#     i += 1    
    
# print()
# print("*",'  ',"*",'  ',"*")

# print()
# j = 1
# s = '       '
# while j <= 2:
#     print('*' ,s, '*')
#     j += 2
    
# print()
# j = 1 
# s = '   '
# while j > 0:
#     print(' ','*',s,'*')
#     j -= 1
    
# print()
# print('    ',"*")
# print() ##Hhearttt

# for i in range(1,4):
#     print("*" * i) #13 apr
    


    
    
    
    
    
    
    