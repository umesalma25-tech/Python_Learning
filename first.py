
# Variables:)



#################### print hello world
# print("Hello world")


#################### print name
# print("Ume")



#################### print triple hashtag
# print("###")



#################### print any number
# print(5)



################# Print Hello name
# name=input("Write your name = ")
# print('Hello', name)


################# Print birthday year
# by=2005
# print(by)



################# Print birthday,month and year
# bd=18
# bm=9
# by=2005
# print(bd,bm,by)


################# Print 1 number
# a=input("Write Any number = ")
# print(a)


################# Print 2 numbers
# a=input("Write First number =")
# b=input("Write Second number =")
# print(a,b)


################ Swap the number
# a=input("write first number =")
# b=input("write second number =")
# c=a
# a=b
# b=c
# print(a,b)

##############################



# #Operators

#################### print addition substraction multiplication division module int.devi.
# a=int(input("write first number = "))
# b=int(input("write second number = "))
# sum=a+b
# subtraction=a-b
# multiplication=a*b
# division=a/b
# intdivision=a//b
# module=a%b
# print(
#     "Sum =", sum,
#     "Subtraction =", subtraction,
#     "Multiplication =", multiplication,
#     "Division =", division,
#     "Integer Division =", intdivision,
#     "Modulus =", module,
#     sep=""
# )


#################### take input from user and print cube of number
# a=int(input("write any number= "))
# f=a**3
# print(f)


#################### take 3 input from user and print average
# a=int(input("write first number= "))
# b=int(input("write second number= "))
# c=int(input("write third number= "))
# average=(a+b+c)/3
# print(average)



#################### take 2 input from user and print quotient and remainder
# a=int(input("write first number= "))
# b=int(input("write second number= "))
# quotient=a//b
# remainder=a%b
# print("quotient=",quotient)
# print("remainder=",remainder)


#################### take input from user and print last digit of number
# a=int(input("Write three digit number= "))
# lastdigit=a%10
# print("lastdigit=",lastdigit)



#################### take input from user and print sum of n numbers
# n=int(input("Enter Number= "))
# f=(n*(n+1)/2)
# print(f)


#################### take input from user and print farenheight 
# c=int(input("Enter celcius= "))
# f=((9*c)/5+32)
# print(f)



#################### take 3 input from user and print percentage 
# s1=int(input("Enter marks= "))
# s2=int(input("Enter marks= "))
# s3=int(input("Enter marks= "))
# p1=(s1/50)*100
# p2=(s2/50)*100
# p3=(s3/50)*100
# print("per=",p1,p2,p3,sep="\n")



#################### take 2 input from user and print largest number that is less than A and can be divided evenly by B
# a=int(input("Enter Number= "))
# b=int(input("Enter Number= "))
# f=(a-(a-1)%b-1)
# print(f)


#################### Swap without using third variable
# a=int(input("Enter Number= "))
# b=int(input("Enter Number= "))
# a=a+b
# b=a-b
# a=a-b
# print(a,b,sep="\n")

      

#################### Just practice
# a = 3
# b = 5
# if(a > b):
#     print(a)
# else:
#     print(b)

########################################


# If-else


#################### Max between 2 num
# a=int(input("Enter Number= "))
# b=int(input("Enter Number= "))
# if(a>b):
#     print(a)
# else:
#     print(b)



#################### print square or rectangle
# a=input("Enter side= ")
# b=input("Enter side= ")
# if(a==b):
#     print("Square")
# else:
#     print("Rectangle")



#################### Print odd or even
# a=int(input("Enter Number= "))
# if(a%2==0):
#     print("Even")
# else:
#     print("Odd")



#################### the last digit of a number (entered by the user) is divisible by 3 or not.
# n=int(input("Enter Number= "))
# lastdigit=n%10
# if(lastdigit%3==0):
#     print("Yes")
# else:
#     print("No")



#################### Check zero positive or negative
# n=int(input("Enter Number= "))
# if(n==0):
#     print("Zero")
# elif(n>0):
#     print("Positive")
# else:
#     print("Negative")



#################### check equal greater or lesser
# a=int(input("Enter Number= "))
# b=int(input("Enter Number= "))
# if(a==b):
#     print("Equal")
# elif(a>b):
#     print("a is greater")
# else:
#     print("b is greater")

#################### max between 3 num
# a=int(input("Enter Number= "))
# b=int(input("Enter Number= "))
# c=int(input("Enter Number= "))
# if (a > b):
#     if(a>c):
#         print("max=", a)
#     else:
#         print("max=", c)
# else:
#     if(b>c):
#         print("max=", b)
#     else:
#         print("max=", c)




####################  4digit+devide7+quotient even
# n=int(input("Enter number= "))
# if(10000>n and n>=1000 and n%7==0):
#     pass
# elif(10000>n and n>=1000):
#     print("No")
# q=n//7
# pass
# if(q%2==0):
#     print("Yes")
# else:
#     print("No")


##################### Leap Year --------
# n=int(input("Enter Number= "))
# if(n%4==0 and n%100==0 and n%400==0):
#     print("leap year")
# elif(n%4==0 and n%100!=0):
#     print("leap year")
# else:
#     print("No")


#################### Max between 4 numbers
# a = int(input("Enter number: "))
# b = int(input("Enter number: "))
# c = int(input("Enter number: "))
# d = int(input("Enter number: "))
# max = a
# if b > max:
#     max = b
# if c > max:
#     max = c
# if d > max:
#     max = d
# print("Maximum number is:", max)




# #################### Max between 4
# a=int(input("Enter number= "))
# b=int(input("Enter number= "))
# c=int(input("Enter number= "))
# d=int(input("Enter number= "))
# if(a>b):
#     if(a>c):
#         if(a>d):
#             print("max=", a)
#         else:
#             print("max=", d)
#     else:
#         if(c>d):
#             print("max=", c)
#         else:
#             print("max=", d)
# else:
#     if(b>c):
#         if(b>d):
#             print("max=", b)
#         else:
#             print("max=", c)
#     if(c>d):
#         print("max=", c)
#     else:
#         print("max=", d)

      

#################### Find grade
# ph=int(input("Enter Number= "))
# ch=int(input("Enter Number= "))
# bi=int(input("Enter Number= "))
# m=int(input("Enter Number= "))
# cp=int(input("Enter Number= "))
# p=((ph+ch+bi+m+cp)/500*100)
# if(p>=90):
#     print("GradeA")
# else:
#     if(p>=80):
#         print("GradeB")
#     else:
#         if(p>=70):
#             print("GradeC")
#         else:
#             if(p>=60):
#                 print("GradeD")
#             else:
#                 if(p>=40):
#                     print("GradeE")
#                 else:
#                     print("GradeF")


                    


         
#################### print gross salary
# bs=int(input("Enter Salary= "))
# if(bs<=10000):
#     print((20*bs/100)+(80*bs/100)+bs)
# else:
#     if(bs<=20000):
#         print((25*bs/100)+(90*bs/100)+bs)
#     else:
#         print((30*bs/100)+(95*bs/100)+100)



#################### find the bill
# u=int(input("Enter Unit= "))
# if(u<=50):
#     print((u*50)*20/100)
# else:
#     if(u<=150):
#         b=(50*0.50)+(u-0.50)*0.75
#         print(b*20/100+b)
#     else:
#         if(u<=250):
#             b=(50*0.50)+(100*0.75)+(u-150)*1.20
#             print(b*20/100+b)
#         else:
#             b=(50*0.50)+(100*0.75)+(100*1.20)+(u-250)*1.50
#             print(b*20/100+b)




# # ################### find square ,rhombus ,rectangle ,irregular quadrilateral ,parellelogram
# ab=int(input("Enter ab= "))
# bc=int(input("Enter bc= "))
# cd=int(input("Enter cd= "))
# da=int(input("Enter da= "))
# ia=int(input("Enter ia= "))
# if(ab==cd):
#     if(cd==da):
#         if(ia==90):
#             print("Square")
#         else:
#             print("Rhombus")
#     else:
#         if(ia==90):
#             print("Rectangle")
#         else:
#             print("Parellelogram")
# else:
#     if(cd==da):
#         print("Rectangle")
#     else:
#         print("Irregular Quadrilateral")
        
      


# n=5
# i = 1
# while i<n:
#     print(i)
#     i=i+1

# name = 'ume'
# n = 3
# if name != 'ume':
#     print('priya')
# else :
#     for i in range(n):
#         print(name)



#################### find valid or invalid and scalene, isosceles, equiangular, acute, obtuse, right angeled.

# a=int(input("Enter number= "))
# b=int(input("Enter number= "))
# c=int(input("Enter number= "))
# if(a+b+c==180):
#     print("Valid")
# else:
#     print("Invalid")
# pass
# if(a==b):
#     if(b==c):
#         print("equiangular","acute angeled", sep="/n")
#     else:
#         print("isosceles")
# else:
#     if(b==c):
#         print("isosceles")
#     else:
#         print("scalene")
# pass
# if(a==90):
#     print("Right angeled")
# else:
#     if(b==90):
#         print("Right angeled")
#     else:
#         if(c==90):
#             print("Right angeled")
#         else:
#             if(a>90):
#                 print("Obtuse angeled")
#             else:
#                 if(b>90):
#                     print("Obtuse angeled")
#                 else:
#                     if(c>90):
#                         print("Obtuse angeled")
#                     else:
#                         print("Acute angeled")







            
#################### secondmax between 4 numbers
# a=int(input("Enter Number= "))
# b=int(input("Enter Number= "))
# c=int(input("Enter Number= "))
# d=int(input("Enter Number= "))
# if(a>b):
#     max1=a
#     max2=b
# else:
#     max1=b
#     max2=a
# if(max1< c):
#     max2=max1
#     max1=c
# else:
#     if(max2 < c):
#         max2=c
#     else:
#         if(max1 < d):
#             max2=max1
#             max1=d
#         else:
#             if(d > max2):
#                 max2=d
# print("secondmax=", max2)

# a = int(input("Enter Number: "))
# b = int(input("Enter Number: "))
# c = int(input("Enter Number: "))
# d = int(input("Enter Number: "))

# if a > b:
#     max1 = a
#     max2 = b
# else:
#     max1 = b
#     max2 = a
# if c > max1:
#     max2 = max1
#     max1 = c
# elif c > max2:
#     max2 = c
# if d > max1:
#     max2 = max1
#     max1 = d
# elif d > max2:
#     max2 = d

# print("secondmax =", max2)


########################################################################
#loops

# #Print your name 100 times
# c=0
# while c<100:
#     print("ume")
#     c=c+1

# #print even number between 100
# c=2
# while c<=100:
#     print(c)
#     c=c+2


# #Print sum of odd numbers
# c=1
# s=0
# while c<=100:
#     s=s+c
#     c=c+2
# print(s)

# # print the product of numbers in the range  M to N.
# m=int(input("ENter Number=" ))
# n=int(input("ENter Number=" ))
# p=1
# while m<=n:
#     p=p*m
#     m=m+1
# print(p)

#find the sum of the squares of the first 9 natural numbers that are divisible by 3.
# n=1
# s=0
# while n<=9:
#     while n%3==0:
#         square=n**2
#         s=s+square
#         n=n+1
#     n=n+1
# print(s)

# total = 0
# count = 0
# number = 3

# while count < 9:
#     square = number * number
#     total = total + square
#     number = number + 3
#     count = count + 1

# print("Sum of squares =", total)



#calculate the sum of the following series where n is input from the user. 1 + 1/2 + 1/3 + 1/4 + 1/5 +…………1/n
# n=int(input("Enter Number=" ))
# i=1
# s=0
# series=""
# while i<=n:
#     s=s+1/i
#     series=series+"1/" + str(i)
#     if i<n:
#         series=series + "+"
#     i=i+1
# print(series)
# print("Sum=", s)



#obtain the HCF and LCM of two numbers.
# a=int(input("Enter Number=" ))
# b=int(input("Enter Number="))
# x=a
# y=b
# while b!=0:
#     r=a%b
#     a=b
#     b=r
# hcf=a
# lcm=(x*y)/hcf
# print("hcf", hcf)
# print("lcm", lcm)






# #obtain the sum of the digits of a given number.
# n=int(input("Enter Number=" ))
# sum=0
# while n>0:
#     lastdigit=n%10
#     sum=sum+lastdigit
#     n=n//10
# print(sum)


#shows the number in reverse order.doubt wrong way
# n=int(input("Enter Number=" ))
# while n>0:
#     lastdigit=n%10
#     print(lastdigit,end="")
#     n=n//10

#shows the number in reverse order.
# n=int(input("Enter Number=" ))
# reverse=0
# while n>0:
#     lastdigit=n%10
#     reverse=reverse*10+lastdigit
#     n=n//10
# print(reverse)


#show how the factors of a given number can be obtained. A factor is a number that can divide another number evenly without leaving a remainder.
# n=int(input("Enter Number=" ))
# c=1
# while c<=n:
#     if n%c==0:
#         print(c)
#         c=c+1
#     else:c=c+1


#identify prime or not prime....
# n=int(input("Enter Number= "))
# i=1
# c=0
# while i<=n:
#     if n%i==0:
#         c+=1
#         i+=1
#     else:
#         i+=1
# if c==2:
#     print("Prime")
# else:
#     print("Not Prime")





#Find Perfect number...the sum of all its factors (excluding the number itself) is equal to the number itself.
# n=int(input("Enter Number= "))
# s=0
# i=1
# while i<n:
#     if n%i==0:
#         s+=i
#         i+=1
#     else:
#         i+=1
# print(s)
# if s==n:
#     print("Perfect")
# else:
#     print("Not Perfect")





# #sum of first N terms of the following series 5+55+555+5555+.... up to N terms.
# n=int(input("Enter Number= "))
# sum=0
# s=0
# i=1
# while i<=n:
#     s=s*10+5
#     sum=sum+s
#     i+=1
# print(sum)






#Input:
# 3
# Output:
# 1
# 1 2 1
# 1 2 3 2 1

# n=int(input("Enter Number= "))
# i=1
# while i<=n:
#     s=""
#     c=1
#     while c<=i:
#         s+=str(c)
#         c+=1
#     j=i-1
#     while j>=1:
#         s+=str(j)
#         j-=1
#     print(s)
#     i+=1




#Input:
# 3
# Output:
# *
# * *
# * * *
# n=int(input("Enter Number= "))
# c=""
# i=1
# while i<=n:
#     c+=str("*")
#     print(c)
#     i+=1






#Input:
# 3
# Output:
# 1
# 2 3
# 4 5 6
# n=int(input("Enter Number= "))
# j=1
# i=1
# while i<=n:
#     s=""
#     c=1
#     while c<=i:
#         s+=str(j)
#         j+=1
#         c+=1
#     print(s)
#     i+=1





# Input:
# 3
# Output:
# * * * * *
# * * * * *
# * * * * *
# n=int(input("Enter Number= "))
# i=1
# while i<=n:
#     s="*****"
#     print(s)
#     i+=1



# Input:
# 5
# Output:
# * * * * *
# * * * *
# * * *
# * *
# *
# n=int(input("Enter Number= "))
# while n>=1:
#     s=""
#     c=1
#     while c<=n:
#         s=s+str("*")
#         c+=1
#     print(s)
#     n-=1





# Input:
# 4
# Output:
# *
# * * *
# * * * * *
# * * * * * * *
# * * * * *
# * * *
# *
# n=int(input("Enter Number= "))
# c=""
# i=1
# while i<=n:
#     c+=str("*")
#     print(c)
#     i+=1
# while n>=1:
#     s=""
#     c=1
#     while c<=n:
#         s=s+str("*")
#         c+=1
#     print(s)
#     n-=1


















#
#15
# n=int(input("Enter Number= "))
# c=""
# i=1
# while i<=n:  
#     c=c+"*"
#     n=n+1 
# print(c)
# L=[]
# L=[23,45,32,25,46,33,71,90]
# while i<8:
#     input(L[i])
#     print(L[i])
#     i=i+1


# L = [23, 45, 32, 25, 46, 33, 71, 90]

# i = 0
# while i < len(L):
#     print(L[i])
#     i = i + 1


# arr=input("Enter something= ").split(',')
# i=0
# while i < len(arr):
#     print(arr[i])
#     i= i + 1
# arr=input("Enter number= ")
# i=2
# arr=['var1','var2','var3']
# arr[2]= 23
# print(arr[i])


# while True:
#     s = input('Enter something : ')
#     if s == 'quit':
#         break
#     print('Length of the string is', len(s))
# print('Done')

# a=int(input())
# if (a < b):


#***
#***
#***
# n = int(input("Enter Number= "))
# num = 1
# while num <= n:
#     j = 1
#     while j <= n:
#         print("*", end=" ")
#         j += 1
#     print(" ")
#     num += 1



##############################################################################Function
#WAF to print the length of a list. (list is the parameter) doubt:)
# numbers=[1,2,3,4,5,6]
# movies=["3 idiots", "dangal", "hum sath sath hain", "hichli", "moana"]
# def calc_len(list):
#     print(len(list))
# # calc_len(movies)
# calc_len(numbers)



# #WAF to print the elements of a list in a single line.(list is the parameter)
# heroes=["oggy", "sinchan", "chhota bheem", "mr bean"]
# def calc_str(list):
#     print(str(list))
# calc_str(heroes)




#WAF to find the factorial of n.(n is parameter)
# def cal_fac(n):
#     fact=1
#     for i in range(1,n+1):
#         fact*=i
#     print(fact)
# cal_fac(2)



# n=5
# fact=1
# for i in range(1,n+1):
#     fact=fact*i
# print(fact)


# #WAF to print odd and even of n.(n is parameter)
# def cal_oddEven(n):
#     if (n%2==0):
#         print("even")
#     else:
#         print("odd")
# cal_oddEven(8)








     
# i=0
# arr=[]
# n=int(input("Enter Number= "))
# while i>n:
#     arr[i]=input()
#     a=arr[i+1]-arr[i]
#     i+=1
# if a==1:
#     print("Yes")    
# else:
#     print("No")



# arr = []
# n = int(input("Enter number of elements: "))

# i = 0
# while i < n:
#     x = int(input())
#     arr.append(x)
#     i += 1

# same = 1
# i = 1
# while i < n:
#     if arr[i] != arr[0]:
#         same = 0
#         break
#     i += 1

# if same == 1:
#     print("Yes")
# else:
#     print("No")




# n=int(input("ENter Number= "))
# c=1
# sum=0
# while c<n:
#     if n%c==0:
#         sum+=c
#         c+=1
#     else:
#         c+=1
# print(sum)



# n=int(input("ENter number= "))
# sum=0
# while n%10!=0:
#     a=n%10
#     sum=sum*10+a
#     b=n//10
#     n=b
# print(sum)








# n=int(input("Enter number= "))
# c=1
# while c<=n:
#     if n%c==0:
#         print(c)
#         c+=1
#     else:
#         c+=1


# n=int(input("Enter number= "))
# c=1
# while c<=n:
#     if n%c==0:
#         c+=1
#     else:
#         c+=1
#         a=n/n
# if a%1==0:
#     print("prime")
# else:
#     print("not prime")





# n=int(input("enter= "))
# c=1
# while c<=n:
#     if n%c==0:
#         c+=1
#     else:
#         c+=1
# a=n%n
# if a%1==0:
#     print("Prime")
# else:
#     print("Not Prime")


# i=0
# arr=[]


# n=int(input("ENter Number= "))
# while i<n:
#     num=int(input)
#     arr.append.x
#     i+=1
# i=0
# while i<n:
#     count=1
#     c=i+1
#     while c<n:
#         while arr[i]==arr[c]:
#             c+=1
#         c+=1
#     while arr[i]!=arr[c]:
#         print(arr[i],"=",count)
#     i+=1


# i = 0
# arr = []

# n = int(input("Enter Number = "))

# # taking input
# while i < n:
#     num = int(input())
#     arr.append(num)
#     i += 1

# i = 0
# visited = []

# # counting frequency
# while i < n:
#     if arr[i] not in visited:
#         count = 1
#         j = i + 1
#         while j < n:
#             if arr[i] == arr[j]:
    #             count += 1
    #         j += 1

    #     print(arr[i], "=", count)
    #     visited.append(arr[i])

    # i += 1




# i = 0
# arr = []

# n = int(input("Enter Number = "))

# # input lena
# while i < n:
#     num = int(input())
#     arr.append(num)
#     i += 1

# i = 0

# # frequency count
# while i < n:
#     j = 0
#     flag = 0

#     # check pehle aa chuka hai ya nahi
#     while j < i:
#         if arr[i] == arr[j]:
#             flag = 1
#             break
#         j += 1

#     # agar pehle nahi aaya
#     if flag == 0:
#         count = 1
#         j = i + 1
#         while j < n:
#             if arr[i] == arr[j]:
#                 count += 1
#             j += 1

#         print(arr[i], "=", count)

#     i += 1












# i=0
# arr=[]
# n=int(input("ENter Number="))

# while i<n:
#     num=int(input())
#     arr.append(num)
#     i+=1
# i=0
# while i<n:
#     c=0
#     count=0
#     while c<i:
#         if arr[i]==arr[c]:
#             count+=1
#         c+=1
#     if count==0:
#         a=1
#         c=i+1
#         while c<n:
#             if arr[i]==arr[c]:
#                 a+=1
#             c+=1
#         print(arr[i],"=",a)
#     i+=1




# n=int(input("Enter="))
# c=1
# while c<=n:
#     if n%c==0:
#         a=c
#         c+=1
#     c+=1
# if n%a==0:
#     print("Prime")
# else:
#     print("Not Prime")



# i=0
# arr=[]
# n=input(())
# while i<n:
#     num=int(input())
#     arr.append(num)
#     i+=1
# i=0
# while i<n:
#     c=i+1
#     d=0
#     while c<n:
#         if arr[i]==arr[c]:
#             d+=1
#         k+=1
#     k=0
#     a=0
#     while k<i:
#         a+=1
#     if d==1 and a==0:
#         print(arr[i])
#     i+=1




# n = int(input("Enter number of elements: "))
# arr = []

# # taking input
# i = 0
# while i < n:
#     num = int(input())
#     arr.append(num)
#     i += 1

# # print("Duplicate elements are:")

# i = 0
# while i < n:
#     j = i + 1
#     found = 0

#     while j < n:
#         if arr[i] == arr[j]:
#             found = 1
#             break
#         j += 1

#     # check if already printed earlier
#     k = 0
#     already_printed = 0
#     while k < i:
#         if arr[i] == arr[k]:
#             already_printed = 1
#             break
#         k += 1

#     if found == 1 and already_printed == 0:
#         print(arr[i])

#     i += 1




###5+55+555
# n=int(input("Enter Number= "))
# sum=0
# d=0
# l=0
# while l<n:
#     sum=sum*10+5
#     d=sum+d
#     l+=1
# print(d)




# i=0
# arr=[]
# n=(input())
# while i<n:
#     num=int(input())
#     arr.append(num)
#     i+=1
# if arr[i]==M:
#     D1=1000
# elif arr[i]==D:
#     D1=500
# elif arr[i]==L:
#     D1=50
# elif arr[i]==X:
#     D1=10
# elif arr[i]==V:
#     D1=5
# elif arr[i]==I:
#     D1=1
# else:
#     if i+1<len(arr):
#         if arr[i+1]==M:
#             D2=1000
#         elif arr[i+1]==D:
#             D2=500
#         elif arr[i+1]==L:
#             D2=50
#         elif arr[i+1]==X:
#             D2=10
#         elif arr[i+1]==V:
#             D2=5
#         elif arr[i+1]==I:
#             D2=1
#         else:
#             if D1<D2:
#                 total=total+(D2-D1)
#                 i+=2
#             else: 
#                 total=total+D2
#                 i+=1


# n=input(())
# arr=[]
# M=1000
# D=500
# C=100
# L=50
# X=10
# V=5
# I=1

# arr[0]=M
# arr[1]=D
# arr[2]=C
# arr[3]=L
# arr[4]=X
# arr[5]=V
# arr[6]=I

# total = 0
# i = 0

# while i < len(roman):
#     if i + 1 < len(roman) and values[roman[i]] < values[roman[i + 1]]:
#         total += values[roman[i + 1]] - values[roman[i]]
#         i += 2
#     else:
#         total += values[roman[i]]
#         i += 1

# print(total)

  




# values = {
#     'I': 1,
#     'V': 5,
#     'X': 10,
#     'L': 50,
#     'C': 100,
#     'D': 500,
#     'M': 1000
# }


# roman=input().upper
# arr = [1000, 500, 100, 50, 10, 5, 1]
# sym = ['M', 'D', 'C', 'L', 'X', 'V', 'I']

# total = 0
# i = 0

# while i < len(roman):
#     curr = arr[sym.index(roman[i])]

#     if i + 1 < len(roman):
#         next_val = arr[sym.index(roman[i + 1])]

#         if curr < next_val:
#             total = total + (next_val - curr)
#             i = i + 2
#             continue

#     total = total + curr
#     i = i + 1

# print(total)












# n=input(("ENter"))
# "M"=1000
# "N"=500
# "C"=100
# "L"=50
# "X"=10
# "V"=5
# "I"=1
# decimal=0
# i=0
# while i<len(n):
#     if i+1<len(n)and n[i]<n[i+1]:
#         decimal=decimal+1-n[i]
#         i+=2
#     else:
#         decimal=decimal+n[i]
    
#         i += 1
# print(decimal)




#roman
# n = input("Enter Roman Number: ").upper()

# roman = {
#     "M": 1000,
#     "D": 500,
#     "C": 100,
#     "L": 50,
#     "X": 10,
#     "V": 5,
#     "I": 1
# }

# decimal = 0
# i = 0

# while i < len(n):
#     if i + 1 < len(n) and roman[n[i]] < roman[n[i + 1]]:
#         decimal = decimal + (roman[n[i + 1]] - roman[n[i]])
#         i = i + 2
#     else:
#         decimal = decimal + roman[n[i]]
#         i = i + 1

# print(decimal)


# n = int(input("Enter size of array: "))

# # arr = []
# print("Enter sorted array elements:")
# for i in range(n):
#     arr.append(int(input()))

# x = int(input("Enter element to search: "))

# low = 0
# high = n - 1
# found = 0

# while low <= high:
#     mid = (low + high) // 2

#     if arr[mid] == x:
#         found = 1
#         break
#     elif x < arr[mid]:
#         high = mid - 1
#     else:
#         low = mid + 1

# if found == 1:
#     print("YES")
# else:
#     print("NO")



# n = int(input("Enter "))
# if n>=50:
#     a=n*0.50
#     b=(20/100)*a
#     c=a+b
#     print(c)
# elif n>=100:
#     a=50*0.50
#     b=(n-50)*0.75
#     c=(a+b)*(20/100)
#     d=a+b+c
#     print(d)
# elif n>=250:
#     a=50*0.50
#     b=100*0.75
#     c=(n-150)*1.20
#     d=(a+b+c)*(20/100)
#     e=a+b+c+d
#     print(e)
# else:
#     a=50*0.50
#     b=100*0.75
#     c=100*1.20
#     d=(n-250)*1.50
#     e=(a+b+c+d)*(20/100) 
#     f=a+b+c+d+e
#     print(f)  
    
# # # x=int(input("enter= "))
# # # n=int(input(("")))
# # # z=1
# # # a=1
# # # s=0
# # # while z<=n:
# # #     c=(x**a)/a
# # #     s=s+c
# # #     a=a+1
# # #     z+=1
# # # print(s)   

# # n=int(input("enter number= "))
# # i=1
# # while n%i==0:
# #     a=n%i
# #     a+=1
# #     i+=1
# # if a==2:
# #     print("Prime")
# # else:
# #     print("Not prime")

# i=0
# arr=[]
# n=int(input("Enter Number= "))
# while i<n:
#     arr.append(int(input("Enter Number= ")))
#     i+=1
# i=0
# while i<n:
#     c=i+1
#     duplicate=0
#     while c<n:
#         if arr[i]==arr[c]:
#             duplicate=1
#         c+=1
#     k=0
#     count=0
#     while k<i:
#         if arr[k]==arr[c]:
#             count=1
#         k+=1
#     if duplicate==1 and count==0:
#         print(arr[i])
#     i+=1
#rotation
# i=0
# arr=[]
# n=int(input("Enter Number= "))


# while i<n:
#     num=int(input(""))
#     arr.append(num)
#     i+=1
# num=int(input("Enter Number= "))
# r=0
# while r<num:
#     first=arr[0]
#     i=0
#     while i<n-1:
#         arr[i]=arr[i+1]
#         i+=1
#     arr[n-1]=first
#     r+=1
# i=0
# while i<n:
#     print(arr[i], end="")
#     i+=1

#18
# a=[]
# b=[]
# m=int(input("Enter Number= "))
# i=0

# while i<m:
#     a.append(int(input))
#     i+=1
# i=0
# j=0
# c=[]

# while i<m and j<n:
#     if a[i] < b[j]:
#         c.append(a[i])
#         i+=1
#     else:
#         c.append(b[i])
#         j+=1
# while i<m:
#     c.append(a[i])
#     i+=1
# while j<n:
#     c.append(b[j])
#     j+=1
# i=0
# while i<len(c):
#     print(c[i], end="")
#     i+=1










# a = list(map(int, input("Enter elements of A: ").split()))
# b = list(map(int, input("Enter elements of B: ").split()))




# i = 0
# j = 0
# c = []

# while i < len(a) and j < len(b):
#     if a[i] < b[j]:
#         c.append(a[i])
#         i += 1
#     else:
#         c.append(b[j])
#         j += 1

# while i < len(a):
#     c.append(a[i])
#     i += 1

# while j < len(b):
#     c.append(b[j])
#     j += 1

# print("Merged array:", c)


# a = list(map(int, input("Enter sorted array A: ").split()))
# b = list(map(int, input("Enter sorted array B: ").split()))

# m = len(a)
# n = len(b)

# # create result array with fixed size
# c = [0] * (m + n)

# i = 0
# j = 0
# k = 0

# while i < m and j < n:
#     if a[i] < b[j]:
#         c[k] = a[i]
#         i += 1
#     else:
#         c[k] = b[j]
#         j += 1
#     k += 1

# while i < m:
#     c[k] = a[i]
#     i += 1
#     k += 1

# while j < n:
#     c[k] = b[j]
#     j += 1
#     k += 1

# print("Merged array:", c)






# s=input("")
# i=0
# total=0
# while i<len(s):
#     if s[i]=="M":
#         v1=1000
#     elif s[i]=="D":
#         v1=500
#     elif s[i]=="C":
#         v1=100
#     elif s[i]=="L":
#         v1=50
#     elif s[i]=="X":
#         v1=10
#     elif s[i]=="V":
#         v1=5
#     elif s[i]=='I':
#         v1=1

#     if i+1<len(s):
#        if s[i+1]=="M":
#         v2=1000
#        elif s[i+1]=="D":
#         v2=500
#        elif s[i+1]=="C":
#         v2=100
#        elif s[i+1]=="L":
#         v2=50
#        elif s[i+1]=="X":
#         v2=10
#        elif s[i+1]=="V":
#         v2=5
#        elif s[i+1]=='I':
#         v2=1

#        if v1<v2:
#         total=total+(v2-v1)
#         i+=2
#        else:
#         total=total+v1
#         i+=1
#     else:
#         total=total+v1
#         i+=1
# print(total)


# n=int(input(""))
# c=2
# a=1
# while c<=n:
#     if n%c==0:
#         a=c*a
#         c+=1
#     else:
#         c+=1
# if n==a:
#     print("Prime")
# else:
#     print("not prime")


# n=int(input("Enter="))
# a=int(input("Enter="))
# b=int(input("Enter="))

# z=n-2
# max3=a
# while z>0:
#     d=max3
#     c=int(input("Enter= "))
#     if a>b:
#         max1=a
#         max2=b
    
#     max1=b
#     max2=a
#     if max2<c:
#         max3=max2
#         max2=c
    
#     max3=c
#     max2=max2
#     if d>=max3:
#         max3=d
#         min=max3
    
#     max3=max3
#     min=d
#     a=max1
#     b=max2
#     z=z-1
# print(max3)
 
# n=int(input("Enter= "))
# l=0
# a=""
# while l<n:
#     i=0
#     while i<n:
#        a=a+"*"
#        print(a)
#        i=i+n
#     l+=1


# i=0
# arr=[]


# n=int(input("Enter Number="))
# while i<n:
#     num=int(input("ENter number=  "))
#     arr.append(n)
#     i+=1
# i=0
# while i<n:
#     while arr[i]>arr[i+1]:
#         max1=arr[i]
#         max2=arr[i+1]
#     max1=arr[i+1]
#     max2=arr[i]


# n=int(input("Enter= "))
# a=int(input("Enter= "))
# b=int(input("Enter= "))
# c=int(input("Enter= "))
# z=n
# c=3
# if c<=n:
#     if a>b:
#         fmax=a
#         smax=b
#     else:
#         fmax=b
#         smax=c
#         if smax>c:
#             tmax=c
#             smax=smax
#         else:
#             tmax=smax
#             smax=c
#             while z>c:
#                 d=int(input("Enter "))
#                 if d>tmax:
#                     tmax=smax
#                     smax=fmax
#                     fmax=d
#                 else:
#                     if d>smax:
#                         tmax=smax
#                         smax=d
#                     else:
#                         if d>tmax:
#                             min=tmax
#                             tmax=d
#                         else:
#                             min=d
#                             tmax=tmax
#                             c+=1
#                         c+=1
#             print(tmax)


# n=int(input(""))
# i=0
# a=""
# c=1
# while c<=n:
#     while i<n:
#         a=a+"*"
#         i+=1
#     print(a)
#     n-=1
#     c=1
#     i=0


# n = int(input())
# i = 0
# a = ""
# c = 1

# while c <= n:
#     while i < n:
#         a = a + "*"
#         i += 1

#     print(a)

#     a = ""   
#     n -= 1
#     c = 1
#     i = 0


# n=int(input("Enter= "))
# a=""
# c=1
# i=0
# while c<=n:
#     j=0
#     j+=c
#     while i<j:
#         a=a+"*"
#         i+=1
    
#     print(a)

#     a=""
#     i+=1
#     c+=1

# i=0
# arr=[]
# n=int(input("Enter= "))
# while i<n:
#     num=int(input("Number= "))
#     arr.append(num)
#     i+=1
# s=0
# second=[]
# n=int(input("Enter= "))
# while s<n:
#     sec=int(input("Number= "))
#     second.append(sec)
#     s+=1
# a=arr
# b=second
# c=a+b
# print(c)

# n=int(input("Enter= "))
# a=""
# c=0
# j=0
# i=0
# k=1
# while c<n:
#     n=0
#     j=k+j
#     n=n+j
#     while i<n:
#         a=a+"*"
#         i+=1
#     b=a
#     a=""
#     c+=1
#     i=0
#     k=2
#     n=0
# c=1
# while c<n:
#     s=j-2
#     n=s
#     i=0
#     while i<n:
#         a=a+"*"
#         i+=1
#     # b=a
#     print(b)
#     a=""
#     c+=1
#     j=s

# n=int(input("Enter number= "))
# j=1
# while j<=2:
#     i=1
#     while i>=j:
#         k=""
#         k=k+"*"
#         i+=1
#     print(k)
#     j+=1
# while j==n:
#     i=1
#     while i>=j:
#         k=""
#         k=k+"*"
#         i+=1
#     print(k)
#     j+=1
# i=1
# while i==1:
#     k=""
#     k=k+"*"
#     i+=1
# while i<=j:
#     k=""
#     k=k+"*"
#     i+=1
# while i>j:
#     k=k+""
#     i+=1
# print(k)
# j+=1


# n=int(input("Enter number= "))
# i=1
# while i<=n:
#     j=1
#     a=0
#     while j<=n:
#         a=(a*10)+j
#         j+=1
#     print(a)
#     j-=2
#     while j>=1:
#         a=(a*10)+j
#         j-=1
#     print(a)
#     i+=1


# x=int(input("Enter number= "))
# n=int(input("Enter number= "))
# z=1
# a=1
# b=1
# s=0
# while z<=n:
#     i=a
#     j=1
#     while i>=1:
#         j=j*i
#         i=i-1
#     if b==z:
#         d=((x**a)/j)
#         s=s+d
#         a=a+2
#         z=z+1
#     else:
#         if z>b:
#             d=((x**a/j))
#             s=s-d
#             b=b+2
#             a=a+2
#             z=z+1
#         else:
#             a=a+2
#             z=z+1
# print(s)
        

# n = int(input("Enter number of elements: "))
# arr = []
# i = 0
# while i < n:
#     arr.append(int(input()))
#     i += 1
# i = 1
# while i < n:
#     c = arr[i]
#     s = i - 1

#     while s >= 0 and arr[s] > c:
#         arr[s + 1] = arr[s]
#         s -= 1

#     arr[s + 1] = c
#     i += 1

# p = 0
# while p < n:
#     print(arr[p],end=" ")
#     p += 1  
# n = 5
# arr = [3,4,5,1,2]

# i = 0
# while i < n - 1:
#     c = 0
#     s= n - i - 1
#     while c < s:
#         if arr[c] > arr[c + 1]:
#             third = arr[c]
#             arr[c] = arr[c + 1]
#             arr[c + 1] = third
#         c += 1
#     i += 1

# p = 0
# while p < n:
#     print(arr[p], end = " ")
#     p += 1

# n = int(input("Enter number= "))
# line = 1
# while line <=2 :
#     i = 1
#     while i >= line:
#         k = ""
#         k = k + "*"
#         i += 1
#     print(k)
#     line = line + 1
# while line < n:
#     s = " "
#     s = "*" + s + "*"
#     print(s)
#     line = line + 1
# while line == n:
#     i = 1
#     while i >= line:
#         k = ""
#         k = k + "*"
#         i += 1
#     print(k)        


# n = int(input("Enter number: "))

# line = 1

# # first part
# while line <= 2:
#     i = 1
#     k = ""
#     while i <= line:
#         k = k + "*"
#         i += 1
#     print(k)
#     line = line + 1

# # middle part
# while line < n:
#     s = ""
#     i = 1
#     while i <= line:
#         s = s + "*"
#         i += 1
#     print(s)
#     line = line + 1

# n = int(input("Enter number: "))
# line = 1

# # first two lines
# while line <= 2:
#     i = 1
#     k = ""
#     while i <= line:
#         k = k + "*"
#         i += 1
#     print(k)
#     line += 1

# # middle hollow part
# while line < n:
#     i = 1
#     k = "*"
#     while i <= line - 2:
#         k = k + " "
#         i += 1
#     k = k + "*"
#     print(k)
#     line += 1

# last line
# i = 1
# k = ""
# while i <= n:
#     k = k + "*"
#     i += 1
# print(k)


# n=int(input("Enter Number= "))
# a=""
# sum=1
# while sum<=n:
#     a=a+"*"
#     print(a)
#     sum+=1

# n=int(input("Enter= "))
# c=0
# a=""
# i=1
# while c<=n:
#     j=2
#     while i<=j:
#         a=a+"*"
#         print(a)
#         i+=1
#     if i==n:
#         i=0
#         a=""
#         while i<n:
#             a=a+"*"
#             print(a)
#             i+=1
#     else:
#         a=a
#         a="*"+a+"*"
#         print(a)
#         i+=1
#         a=a+a
#         c+=2
# n=int(input("Enter Number= "))#Fabonacci
# i=1
# a=0
# b=1
# print(a)
# while i<n:
#     c=a+b
#     print(c)
#     b=a
#     a=c
#     i+=1

# a=int(input("Enter Number= "))
# i=2
# while i<a:
#     if a%i!=0:
#         print("Prime Number")
#         i+=1
#     else:
#         print("Not Prime")

# n=int(input("Enter Number= "))
# a=1
# i=0
# sum=0
# while a<=n:
#     i=(i*10)+5
#     sum=sum+i
#     a+=1
# print(sum)

# Take input
# a = list(map(int, input("Enter first sorted array: ").split()))
# b = list(map(int, input("Enter second sorted array: ").split()))

# i = 0
# j = 0

# union = []
# intersection = []

# while i < len(a) and j < len(b):

#     if a[i] < b[j]:
#         union.append(a[i])
#         i += 1

#     elif a[i] > b[j]:
#         union.append(b[j])
#         j += 1

#     else:
#         union.append(a[i])
#         intersection.append(a[i])
#         i += 1
#         j += 1

# # Add remaining elements
# while i < len(a):
#     union.append(a[i])
#     i += 1

# while j < len(b):
#     union.append(b[j])
#     j += 1

# print("Union:", union)
# print("Intersection:", intersection)


# Input (arrays must be sorted)
# a = list(map(int, input().split()))
# b = list(map(int, input().split()))

# # Merge once (since you wanted that)
# merged = a + b

# # ---------- UNION ----------
# union = []
# i = 0
# j = 0

# while i < len(a) and j < len(b):
#     if a[i] < b[j]:
#         union += [a[i]]
#         i += 1
#     elif a[i] > b[j]:
#         union += [b[j]]
#         j += 1
#     else:
#         union += [a[i]]
#         i += 1
#         j += 1

# while i < len(a):
#     union += [a[i]]
#     i += 1

# while j < len(b):
#     union += [b[j]]
#     j += 1


# a = int(input("Enter= "))
# b = int(input("Enter= "))
# c = int(input("Enter= "))
# d = int(input("Enter= "))

# if a > b:
#     max1 = a
#     min1 = b
# max1 = b
# min1 = a
# if c > d:
#     max2 = c
#     min2 = d
# max = d
# min2 = c
# if max1 > max2:
#     if max2 > min1:
#         print(max2)
#     print(min1)
# else:
#     if max1 > min2:
#         print(max1)
#     else:
#         print(min2)
# n = int(input("Enter= "))
# i = 1
# j = 1
# sum = " "
# while i <= 2:
#     while j == i:
#         sum += "*"
#         j += 1
#     print(sum)
#     i += 1
# s = " "
# while i < n:
#     print("*"+s + "*")
#     s += " "
#     i += 1
# s = " "
# i = n
# j = 1
# while j <= i:
#     s += "*"
#     j = j + 1
# print(s) seemaaa



# # ---------- INTERSECTION ----------
# intersection = []
# i = 0
# j = 0

# while i < len(a) and j < len(b):
#     if a[i] < b[j]:
#         i += 1
#     elif a[i] > b[j]:
#         j += 1
#     else:
#         intersection += [a[i]]
#         i += 1
#         j += 1

# print(union)
# print(intersection)
# n=int(input("Enter Number= "))
# i=2
# m=int(input(""))
# c=int(input(""))
# while i <= n:
#     hcf = c % m
#     while hcf != 0:
#         if m % hcf != 0:
#            b = m % hcf
#            hcf = hcf % b
#         else:
#             m = hcf 
#             i += 1
#             if i <= n:
#                 c = int(input(""))
#         m = m
#         i += 1
#         if i <= n:
#                 c = int(input(""))
#         print(m)
# print(m)
# n=int(input("Enter Number= "))
# a=int(input("Enter Number= "))
# b=int(input("ENter Number= "))
# while a <= b:
#     rem = b % a
#     if rem != 0:
#         b = a
#         a = rem
#     else:
#         i=2
#         while i < n:
#             c=int(input("Enter Number= "))
#             i += 1
#             rem = c % a
#             if rem == 0:
#                 while i < n:
#                   c=int(input("Enter Number= "))
#                   i += 1
#                   rem = c % a
#                 print(a)
#             a = a + 1
#         print(a)
# c = b
# b = a
# a = c
# n=int(input("Enter Number= "))  
# c = 1
# a = ""
# i = 1
# m = "*"   
# while c <= n:
#     j = 2
#     while i <= j:  
#         a = a + "*"
#         print(a)
#         i += 1
#     if i == n:
#         i = 0
#         a = ""
#         while i < n:
#             a = a + "*"
#             i += 1
#         print(a)
#     else:
#         m = m + ""
#         a = m + "*"
#         print(a) 
#         i += 1
#         c += 2   
            
# n=int(input(""))
# i=1
# while i <= n:
#     j = 1
#     sum = ""
#     while j <= i:
#         sum = "*****"
#         j += 1
#     print(sum)
#     i += 1

# a = [3,6,7,5,1,0]
# i = 0
# c = 1
# num = int(input("Enter number= "))
# while a[i] + a[c] != num:
#     i += 1
#     c += 1
# print(a[i],a[c])

# n = int(input("Enter Number= "))
# a = 1
# i = 1
# sum = ""
# b = "*****"
# while i <= n:
#     sum = b
#     print(sum)
#     i += 1

# n = 5
# i = 0
# c = 1
# arr = [5,5,6,4,3]
# num=int(input(""))
# while c < n:
#     if arr[i] + arr[c] != num:
#         c += 1
#     print(arr[i],arr[c])

# a = int(input("Enter Number: "))
# b = int(input("Enter Number: "))
# c = int(input("Enter Number: "))
# d = int(input("Enter Number: "))

# if a > b:
#     max = a
#     min = b
# else:
#     max = b
#     min = a
# if c > max:
#     max1 = c
#     min1 = max
# else: 
#     max1 = max
#     min1 = c
# if d > max1:
#     max2 = d
#     min2 = max1
# else:
#     max2 = max1
#     min2 = d
# if min2 > min:
#     max2 = min2
#     min3 = min
# else:
#     max2 = min
#     min3 = min2

# print(max2)



# n=int(input("Enter =  "))
# i = 1
# s = ""
# while i <= n:
#     s = s + "*"
#     i += 1
# print(s)
# i = i - 2
# while i >= 1:
#     s = s - "*"
#     print(s)
#     i = i - 1

# n=int(input("Enter= "))
# c = 1 
# a = ""
# i = 1
# m = "*"
# p = ""
# while c < n:
#     j = 2
#     if  i <= j:
#         a = a + "*"
#         print(a)
#         i += 1
#         c += 1
#     else:
#         if i < n:
#             m = p + m + "*"
#             a = m + "*"
#             print(a)
#             i += 1
#         i = 1
#     while i <= n:
#         a = a + "*"
#         i += 1
#     print(a)
#     c += 1
# def user():
#     """Say Hello """
#     print("Hello!")
# user(2)

# def greeting(username):
#     """Display Greeting to anyone """
#     print("Hello", username , "How are you?")
# greeting("Rani")
# greeting("Priti")

# def petinfo(pet,pet_name):
#     """Display about pet"""
#     print("I have a", pet, "It's name is", pet_name, sep="\n")
# petinfo("Dog","Blackey")

# def name(firstname, Lastname):
#     """Return the full name"""
#     fullname=firstname,Lastname
#     return fullname
# name2 = name("Tom", "Jerry")
# print(name2)
# n = 5
# i = 1
# while i <= n:
#     if i < n:
#         print(i, ",",end="  ")
#     if i == n:
#         print(i)
#         i += 1
#     continue

# a = int(input("Enter Number= "))
# n = 1 
# while n <= a:
#     sum = ""
#     i = 0
#     while i <= n:
#         sum = sum + i + "*"
#         print(sum)
#         i += 1
#         n += 1


# import numpy as np
# from pygam import LinearGAM
# import matplotlib.pyplot as plt

# # 1️⃣ Create sample data
# X = np.linspace(0, 5, 100)
# y = np.sin(X) + np.random.normal(0, 0.2, 100)

# # reshape X (important for pygam)
# X = X.reshape(-1, 1)

# # 2️⃣ Create and train model
# gam = LinearGAM().fit(X, y)

# # 3️⃣ Predict values
# y_pred = gam.predict(X)

# # 4️⃣ Plot results
# plt.scatter(X, y)
# plt.plot(X, y_pred)
# plt.show()
        
# n = int(input(""))
# a = 1
# while n >= a:
#     a = "*"
#     print("*")
#     a = 1
# if a <= n:
#     i = 1
#     s = 0
#     while i <= a:
#         i += 1
#         z = "*" + s + "*"
#         s = s + ""
#     a += 1
#     print(z)
# else:
#     if n <= a:
#         c = 0
#         s = ""
#         while c >= n:
#             c += 1
#             s += "*"
#         print(s)


# a = int(input("Enter = "))
# b = int(input("Enter = "))
# if a < b:
#     small = b
# else:
#     small = a
# hcf = 1
# i = 1
# while i <= small:
#     while a % i == 0:
#         while b % i == 0:
#             hcf = i
#             i += 1
#         i += 1
#     i += 1
# lcm = a * b / hcf
# print(hcf)
# print(lcm) wrong

# a = int(input("Enter = "))
# b = int(input("Enter = "))
# sum = a % b
# if a > b:
#     while a % b == 0:
#         c = a
#         b = c
#         a = b
#     hcf = sum
#     print(hcf)
#     lcm = a * b / hcf
#     print(lcm)
# else:
#     if b % a == 0:
#         c = a
#         a = b
#         b = c
#     else:
#         hcf = sum
#         print(hcf)
#         lcm = a * b / hcf
#         print(lcm)
# n = int(input("Enter number= "))
# i = 1
# j = 1
# s = ""
# m = ""
# while i <= n:
#     while i != n:
#         while j <= 2:
#             while j <= i:
#                 s += "*"
#                 j += 1
#             print(s)
#             i += 1
#         while j <= i:
#             print("*" , m , "*")
#             m += " "
#             j += 1
#         i += 1
#     j = 1
#     s = ""
#     while j <= i:
#         s += "*"
#         j += 1
#     print(s)
#     break
    # break muskann        
# n = int (input("Enter Number= "))
# a = 0
# b = 1
# i = 1
# while i <= n:
#     print(a, end= " ")
#     c = a + b
#     a = b
#     b = c
#     i = i + 1
# print(" ") yashikaa


# n = int(input("Enter= "))
# i = 1
# a = int(input(""))
# b = int(input(""))
# if a > b:
#     max1 = a
#     max3 = b
# max1 = b
# max3 = a
# while i <= n:
#     c = int(input(""))
#     if c > max1:
#         max2 = max1
#         max1 = c
#         max3 = max2
#         i += 2
#     else:
#         max1 = max1
#         max2 = max3
#         max3 = c
#         if max2 > max3:
#             max1 = max1
#             max2 = max2
#             max3 = max3
#             i += 2
#         else:
#             max1 = max1
#             max3 = max2
#             i += 2
# print(max3)

# a = int(input(""))
# b = int(input(""))
# x = (a-1)//b
# n = x*b
# print(n)
# n = int(input("Enter= "))
# a = int (input("Enter"))
# i = 1
# while i <= (n-1):
#     b = int(input(""))
#     while b == 0:
#         c = a % b
#         # b = int(input("Enter "))
#         a = b
#         b = c
#     i += 1
# print(a)

# import unittest
# def name(firstname, Lastname):
#     """Return the full name"""
#     fullname=firstname,Lastname
#     return fullname
# name2 = name("Tom", "Jerry")
# print(name2)
# unnitest.main()


# import unittest

# def add(a, b):
#     return a + b

# class TestAdd(unittest.TestCase):

#     def test_add(self):
#         self.assertEqual(add(2,3), 5)

# if __name__ == "__main__":
#     unittest.main()






###########Testing code

# import unittest
# def fullname(first,last):
#     """Display first and last name"""
#     full_name = first , last
#     return full_name


# class NameTestCase(unittest.Testcase):
#     """Do names like 'kalua don' work?"""
#     formatted_name = fullname("Kalua","Don")
#     self.assertEqual(formatted_name, "Kalua Don")

# unittest.main()


# import unittest#######Passing test

# def fullname(first, last):
#     """Return first and last name as a string"""
#     full_name = first + " " + last
#     return full_name

# class NameTestCase(unittest.TestCase):
#     """Do names like 'Tillu Kumar' work?"""
    
#     def test_fullname(self):
#         formatted_name = fullname("Kalua", "Don")
#         self.assertEqual(formatted_name, "Kalua Don")

# if __name__ == "__main__":
#     unittest.main()

# import unittest  ##Failing test
# def fullname(first,middle,last):
#     """Display full name"""
#     full_name = first , middle , last
#     return full_name

# class NameTestCase(unittest.TestCase):
#     """Do name like "tillu kumar yadav" work?"""

#     def test_fullname(self):
#         formatted_name = fullname("tillu","kumar")
#         self.assertEqual(formatted_name,"tillu kumar ")

# if __name__ == "__main__":
#     unittest.main()


# import unittest ##Responding to a failed test
# def get_formatted_name(first, last, middle=''):
#     """Generate a neatly formatted full name."""
#     if middle:
#         full_name = first + ' ' + middle + ' ' + last
#     else:
#         full_name = first + ' ' + last
#     return full_name.title()

# class NameTestCase(unittest.TestCase):
#     """Do name like tillu kumar works?"""

#     def test_get_formatted_name(self):
#         formatted_name = get_formatted_name("Tillu", "Yadav")
#         self.assertEqual(formatted_name,"Tillu Yadav")
    
# if __name__ == "__main__":
#     unittest.main()

# import unittest  ###Adding a new test
# def get_formatted_name(first, last, middle=''):
#     """Generate a neatly formatted full name."""
#     if middle:
#         full_name = first + ' ' + middle + ' ' + last
#     else:
#         full_name = first + ' ' + last
#     return full_name.title()

# class NameTestCase(unittest.TestCase):
#     """Do name like tillu kumar works?"""

#     def test_get_formatted_name(self):
#         formatted_name = get_formatted_name("Tillu", "Yadav", "Kumar")
#         self.assertEqual(formatted_name,"Tillu Yadav Kumar")

#     def test_first_last_middle_name(self):
#         """Do names like 'Tillu Yadav Kumar' work?"""
#         formatted_name = get_formatted_name('Tillu', 'Yadav', 'Kumar')
#         self.assertEqual(formatted_name, 'Tillu Yadav Kumar')

    
# if __name__ == "__main__":
#     unittest.main()


##A class test 
# import unittest
# class AnonymousSurvey():
#     """Collect ansers to a survey que."""
#     def __init__(self,question):
#         """Store a ques., and prepare to store responses."""
#         self.question = question
#         self.responses = []

#     def show_questions(self):
#         """Show the survey questions"""
#         print(self.question)

#     def store_response(self,new_response):
#         """Collect the new responses"""
#         self.responses.append(new_response)
    
#     def show_results(self):
#         print("Survey Results.")
#         for response in self.responses:
#             print('-', response)

# # Define a question, and make a survey.
# question = "What language did you first learn to speak?"
# my_survey = AnonymousSurvey(question)


# # Show the question, and store responses to the question.
# my_survey.show_questions()
# print("Enter 'q' at any time to quit.\n")


# while True:
#     response = input("Language: ")
#     if response == 'q':
#         break
#     my_survey.store_response(response)

# # Show the survey results.
# print("\nThank you to everyone who participated in the survey!")
# my_survey.show_results()

# class TestAnonymousSurvey(unittest.TestCase):
#     """Test for the class anonymoussurvey"""

# def test_store_single_responses(self):
#     question = "What language did you first learn to speak?"
#     my_survey = AnonymousSurvey(question)
#     my_survey.store_response('English')

#     self.assertIn('English', my_survey.responses)

# unittest.main()



##Handling the ZeroDivision Exception
# print(5/0)

#Using a try except
# try:
#     print(5/0)
# except ZeroDivisionError:
#     print("You can't devide by zero")


# print("Give me one number i will devide that") ##Using exceptions to prevent crashes
# print("Enter 'q' to quit")

# while True:
#     first_number = int(input("Enter Number= "))
#     if first_number == 'q':
#         break
#     second_number = int(input("Enter Number= "))
#     if second_number == 'q':
#         break
#     answer = first_number / second_number
#     print(answer)

# print("Give me one number i will devide that") #The else block
# print("Enter 'q' to quit")

# while True:
#     first_number = input("Enter Number= ")
#     if first_number == 'q':
#         break
#     second_number = input("Enter Number= ")
#     if second_number == 'q':
#         break
#     try:
#         answer = int(first_number) / int(second_number)
#     except ZeroDivisionError:
#         print("You Can't devide")
#     else:
#         print(answer)###Chap10



# chap7
# Rental_car = input("What kind of rental car you would like?= ")
# print("Let me see if i can find you a",Rental_car)

# n = int(input("How many people are in your dinner group= "))
# if n > 8:
#     print("You will have to wait for a table")
# else:
#     print("Yout table is ready")


# n = int(input("Enter Number= "))
# num = int(input("Enter Number= "))
# if n*num == int(10):
#     print("Yes")
# else:
#     print("No")


# n = int(input(""))
# if n % 10 == 0:
#     print("Yes")
# else:
#     print("No")


# pizza_toppings = " "
# while pizza_toppings != "quit":
#     pt = input("Enter toppings name=" )
    
# if pt != "quit":
#     print(pizza_toppings)
    

# alein_o = {'color':'green','points':5}
# print(alein_o)
# alein_o['x_position'] = 0
# alein_o['y_position'] = 'maala'
# print(alein_o) ##Adding new keyvalue pair


# dict = {}
# dict['hello'] = 'how are youu'
# dict['hey'] = 'I am very fine'
# print(dict) starting with empty dictionary


# user_1 = {
#     'username': 'efermi',
#     'first':'enrico',
#     'last':'fermi'
# }
# user_2 = {
#     'username': 'efermi',
#     'second':'enrico',
#     'lst':'fermi'
# }
# user_3 = {
#     'username': 'efermi',
#     'third':'enrico',
#     'la':'fermi'
# }
# users = [user_1,user_2,user_3]
# for key , value in user.items():
#     print("Key:", key)
#     print("Value:",value)

    
# for name in user.keys():
#     print(name.title())

# for name in sorted(user.keys()):
#     print(name.title())
    
# for value in user.values():
#     print(value.title())

# for user in users:
#     print(user)







        


# dictionary in dictionary
# user = {
#     'user2': {
#         'first':'albert',
#         'second':'einstein'
#     },
#     'user3': {
#         'first': "kalu",
#         'second': 'paalu'
#     }
# }

# for username, user_info in user.keys():
#     print("\nUsername:", username)
#     full_name = user_info['first'] + " " + user_info['second']
#     print("\tfullname:", full_name)
    
    
# list inside dictionary
# apple = {
#     "fruit":[1,2,3,4],
#     'skills':["Nothing"]
    
# }
    
# for apples in apple['skills']:
#     print(apples)


# list of dictionary

# a = {'apple', 'ball','cat'}
# b = {'dog','ele','fish'}
# c = [a,b]
# for cis in c:
#     print(cis)
    
    
# # print("\tpython") # for new tab
# lang = '"Python"'
# print(lang.rstrip())
# print(lang.lstrip())
# print(lang.strip())
# print("Alphabets:\nApple\nBall\nCat") \n for add new line




# cats = ['meow','kalli','luca']

# print(len(cats))
# del cats[0]
# print(cats) 




# "first":'Kalu',
#     "Second": "Palu",
#     "third":"Daalu"

# list = ['apple', 'ball', 'cat','ele']
# print(list[0:3])
# print(list[3:])
# print(list[2:])
# print(list[:])



# squares = [value ** 2 for value in range(1,11)]
# print(squares)

# hello = {1,2,3,4,5}
# print(hello)

##Simple example of if else
# cars = ['audi','bmw','subaru','toyoto']
# cars = []
# for car in cars:
#     if car == 'bmw':
#         print(car.upper())
#     else:
#         print(car.title())
# if 'bmw' in cars:
#     print(cars)
# else:
#     print("Sorry we didn't find anything")

# for car in cars:
#     if car == []:
#         print("This is empty list")
# else:
#     print("are you sure you want something")

# def adding(a,b):
#     d = a + b
#     print(d)
# # adding(5,7)
# adding(76543,223464787)


#Encapsulation
# class BankAccount():
#     def __init__(self,name,balance):
#         self.__name = name
#         self.__balance = balance
    
#     def __init__(self,deposit):
#         self.deposit = deposit
#         print("Deposited:amount")
        
#     def __init__(self,withdraw):
#         self.withdraw = withdraw
#         print("Insufficient Balance")
        
# acc = BankAccount("Ume", 1000)
        
# def get_balance():
#     print(acc.get_balance())
#     acc.display_account()    ##Not completed
        
        
# class BankAccount:
#     def __init__(self, name, balance):
#         self.__name = name
#         self.__balance = balance

#     def deposit(self, amount):
#         if amount > 0:
#             self.__balance += amount
#             print(f"Deposited: {amount}")
#         else:
#             print("Invalid amount")

#     def withdraw(self, amount):
#         if amount > self.__balance:
#             print("Insufficient balance")
#         else:
#             self.__balance -= amount
#             print(f"Withdrawn: {amount}")

#     def get_balance(self):
#         return self.__balance

#     def display_account(self):
#         print(f"Name: {self.__name}, Balance: {self.__balance}")


# # Using the class
# acc = BankAccount("Ume", 1000)

# acc.deposit(500)
# acc.withdraw(300)
# acc.withdraw(2000)

# print(acc.get_balance())
# acc.display_account()      #########Completed.
        
# print('she said ,"I am very happy"')

##Lower level


    


        














































#Title,Upper,lower
# print("hello world".title())
# print("hello world".upper())
# print("hello world".lower())



# #Concatenation
# name_1="Ume"
# name_2="Salma"
# full_name=name_1 +""+ name_2
# print(full_name)



#Add New line \n:
# a= "Hey i am ume, and i just want to say something to youu.. \ncan i say?"
# print(a)

#Stripping whitespace
# var_1=  "'python'"
# print(var_1.rstrip())
# print(var_1.lstrip())
# print(var_1.strip())

#-1 concept
# a=["hey", "how"]
# print(a[-1])


#Modyfying elements 
# a=[1,2,3,4]
# a[1]=5
# print(a)

#Appending Elements
# a=[2,3,4,5,6,7]
# a.append(8)
# print(a)

#Inserting element
# a=[1,2,3]
# a.insert(0,0)
# print(a)

#Removing element (del statement)
# a=[1,2,3,4]
# del a[3]
# print(a)

#Removing Element (pop method)
# a=[1,2,3,4]
# a.pop(3)
# print(a)


#Removing Element (By Value)
# a=[1,2,3,4,5]
# a.remove(2)
# print(a)


#Sorting a list permanently with the sort()method
# a=["Banana", "Cat", "Apple"]
# print(a.sort())



##Chapter6
##Dictionaries
# A simple dictionary
# Fruits = {
#     "A":"Apple", "B": "Banana" 
# }
# print(Fruits)
# print(Fruits["A"])

##Working with dictionary
# veges = {
#     "A":"Tomato", "Rate": 50
# }
# print(veges["Rate"])


##Accessing value in  a dictionary
# veges = {
#     "A":"Tomato", "Rate": 50
# }
# print("My fav vege is", veges["A"], "and that's rate", veges["Rate"],"kg")


####Adding new key value pairs
# veges = {
#     "A":"Tomato", "Rate": 50
# }
# veges["Discount"] = 20
# print(veges)


#####starting with an empty dictionary
# veges = {}
# veges["name"] = "Rani"
# veges["age"] = 19
# veges["fav. color"] = "Black"
# print(veges)

##Modyfying the dictionary
# input = input("Enter your input= ")
# dics = {
#     "name" : "Rani" , "Age":19
# }
# if input == "name":
#     print(dics["name"])
# else:
#     if input == "age":
#         print(dics["Age"])
#     else:
#         print("Wrong Input")

###Removing KEy Value Pair
# veges = {
#     "A":"Tomato", "Rate": 50
# }
# del veges["Rate"]
# print(veges)


###A dictionary of similar objects
# fav_colors = {
#     "a":"black", "b":"blue", "c":"green"
# }
# print("her fav. color is", fav_colors["a"])


###Looping through a dic
# fav_colors = {
#     "a":"black", "b":"blue", "c":"green"
# }
# for key, color in fav_colors.items():
#     print("key :", key)
#     print("value :", color)


###Looping through all key value pair
# fav_colors = {
#     "a":"black", "b":"blue", "c":"green"
# }
# for color in fav_colors.keys():
#     print(color.title())

###Looping through all the keys in a dictionary
# fav_colors = {
#     "a":"black", "b":"blue", "c":"green"
#  }
# for color in sorted(fav_colors.keys()):
#     print(color + " " + "Thankyou for taking the poll")


#####Looping through all the values in dictionary
# fav_colors = {
#     "a":"black", "b":"blue", "c":"green"
#   }
# for color in fav_colors.values():
#     print(color)




##Nesting
# fav_colors = {
#     "a":"black", "b":"blue", "c":"green"
#    }
# unfav_color = {
#     "A" : "Brown" , "B": "Red", "C" : "Dark"
# }
# colors = [fav_colors , unfav_color]
# for color in colors:
#     print(color)

###A list of dictionaries
# aliens = []
# for alien_number in range(30):
#     new_alien = {'color': 'green', 'points': 5, 'speed': 'slow'}
#     aliens.append(new_alien)
# for alien in aliens[:5]:
#     print(alien)
# print("...")
# print("Total number of aliens: ", str(len(aliens)))



###A list in a dictionsry
# pizza = {
# 'crust': 'thick',
# 'toppings': ['mushrooms', 'extra cheese'],
# }
# print("You ordered a " + pizza['crust'] + "-crust pizza " +
# "with the following toppings:")


#A dictionary in a dictionary
# user = {
#     "color" : "black",
#         "address" : {
#             "color2" : "blue", 
#             "pincode" : "496113"
#             }
    
# }


# user = {
#     "name" : "priya",
#         "addres" : {
#             "city" : "raigarh",
#             "pincode" : "123456"
#         }
    
# }

# print(user["addres"]["city"])
# print(user["color"])



########Chapter 9
#Classes
# Creating and using a class
# class UserInfo():
#     """Display user information"""

#     def __init__(self, name , age):
#         """Display Attribute"""
#         self.name = name
#         self.age = age

#     def user(self):
#         """Display user's age and name"""
#         print("My Name Is", self.name.title() , "I am ", str(self.age), "year's old")
# user1 = UserInfo("Ume",20)###Creating multiple instances
# user2 = UserInfo("Fulkumari",21)

# user1.user()###Calling method
# user2.user()


# ######Working with classes and instances
# # The car class 
# class Car():
#     def __init__(self, name , model , year):
#         """Display attributes"""
#         self.name = name
#         self.model = model
#         self.year = year
         
#     def msg(self):
#         print("I have a car my car's name is", self.name.title(),"And my car's model is", self.model.title(), "and launched year",str(self.year))

# car = Car("BMW","S",2016)
# car.msg()

# #####Default value for an attribute
# class Car():
#     def __init__(self, name , model , year):
#         """Display attributes"""
#         self.name = name
#         self.model = model
#         self.year = year
#         self.odometer_reading = 0
         
#     def msg(self):
#         print("I have a car my car's name is", self.name.title(),"And my car's model is", self.model.title(), "and launched year",str(self.year))

#     def read(self):
#         print("This car has",self.odometer_reading, "miles on it")

# car = Car("BMW","S",2016)
# car.msg() 
# car.read()   


# ###MOdyfying an attribute's value direct
# class Car():
#     def __init__(self, name , model , year):
#         """Display attributes"""
#         self.name = name
#         self.model = model
#         self.year = year
#         self.odometer_reading = 0
         
#     def msg(self):
#         print("I have a car my car's name is", self.name.title(),"And my car's model is", self.model.title(), "and launched year",str(self.year))

#     def read(self):
#         print("This car has",self.odometer_reading, "miles on it")

# car = Car("BMW","S",2016)
# car.odometer_reading = 23
# car.msg() 
# car.read()   

# ###Inheritance


        
###hapter 10
# with open('pi_digits.txt') as file_object:
#     contents = file_object.read()
#     print(contents)


# with open ('pi_digits.txt') as file_object:
#     contents = file_object.read()
#     print(contents)



# n = int(input("Enter = "))
# c = " "
# i = 0
# a = 1
# d = 2
# while i <= n:
#     j = 1
#     while i < j:
#         c += str(a)
#         l = c
#         print(l)
#         i += 1
#     while i < d:
#         a += 1
#         c += str(a)
#         i += 1
#     while a > 1:
#         s = " "
#         b = a - 1
#         s += str(b)
#     l = c + s
#     i += 1
#     d = n + 1
# print(l)

# n = int(input("Enter= "))
# if n <= 2:
#     print("Not Possible")
# else:
#     a = int(input("Enter number= "))
#     b = int(input("Enter number= "))
#     if a > b:
#         max = a
#         min = b
#     else:
#         max = b
#         min = a
#         i = 3
#         while i <= n:
#             c = int(input("Enter = "))
#             if max > c:
#                 max = max
#                 min = c
#             max = c
#             min = max
#             if min > c:
#                 max = min
#                 min = c
#             max = c 
#             min = min
#             i += 1
#         print(max)
#         print(min)    

# n = int(input("ENter number = "))
# a = int(input("enter number"))
# b = int(input("enter number"))
# i = 3
# while i <= n:
#     while i != 2:
#         c = int(input("Enter number= "))
#         if max > c:
#             max2 = max
#             min2 = c
#         max2 = c
#         min2 = max
#         if min > min2:
#             max3 = min
#             min3 = min2
#         max3 = min2
#         min3 = min
#         if min > min3:
#             max4 = min
#             min4 = min3
#         max4 = min3
#         min4 = min
#         i += 1
#     if a > b:
#         max = a
#         min = b
#     max = b
#     min = a
#     i += 1
# print(max2)
# print(min4)
# n = int(input("Enter = "))
# a = int(input("Enter = "))
# i = 1
# while i < n:
#     b = int(input("Enter = "))
#     while b == 0:
#         c = b % a
#         a = b
#         b = c
#     i += 1
# print(a)


# import django
# print(django.get_version())



# s = int(input("Enter number = "))
# h = int(input("Enter number = "))
# d = int(input("Enter number = "))
# if s <= 10000:
#     h = 0.2 * s
#     d = 0.8 * s
#     print(s + h + d)
# elif s <= 20000:
#     h = 0.25 * s
#     d = 0.9 * s
#     print(s + h + d)
# elif s > 20000:
#     h = 0.3 * s
#     d = 0.95 * s
#     print(s + h + d)
# else:
#     h = 0.25 * s
#     d = 0.9 * s
#     print(s + h + d)

# n = int(input("Enter number= "))
# a = 1
# j = 0
# while a <= n:
#     i = 1
#     while i <= a:
#         j += 1
#         print(j,end=" ")
#         i += 1
#     print(" ")
#     a += 1

# n = int(input("Enter = "))
# a = int(input("Enter = "))
# b = int(input("Enter = "))
# c = int(input("Enter = "))
# count = 3
# if a > b:
#     if a > c:
#         fmax = a
#         if b < c:
#             smax = b
#             tmax = c
#         else:
#             smax = c
#             tmax = b
#     else:
#         fmax = b
#         if a > c:
#             smax = a
#             tmax = c
#         else:
#             smax = c
#             tmax = a
# elif b > c:
#     fmax = b
#     if a > c:
#         smax = a
#         tmax = c
#     else:
#         smax = c
#         tmax = a
# else:
#     fmax = c
#     if a > b:
#         smax = a
#         tmax = b
#     else:
#         smax = b
#         tmax = a
# while count < n:
#     count += 1
#     z = int(input("Enter number = "))
#     if z >= fmax:
#         if smax > tmax:
#             tmax = smax 
#             smax = smax
#             fmax = z
#         else:
#             smax = smax
#             fmax = z
#     elif z >= smax:
#         if smax > tmax:
#             tmax = smax
#             smax = z
#         else:
#             smax = z
#     elif z > tmax:
#         tmax = z
#     else:
#         tmax = tmax
# print(tmax) Rashmiiii


# n = int(input("enter = "))
# x = int(input("ENter = "))
# i = 1
# sum = 0
# j = 1
# while j <= n:
#     while i % 2 == 1:
#         c = x**i
#         y = c / i
#         sum += y
#         i += 2
#         j += 1
#     i += 2
# print(sum)

# magicians = ['alice', 'david', 'carolina']
# for magician in magicians:
#     print(magician)









































































































































































































































































































































































































































































# myname = [ "ume", "anamika","rani"]
# print(myname)
# my_frd_list = myname









































































































































































# #Chapter 2
# #######Practice one
# Simple_Message="Hey how are you?"
# print(Simple_Message)


# ######Practice two
# Simple_Message="Hey how are you?"
# Simple_Message="I am Fine!"
# print(Simple_Message)


# ######Practice 3
# Name="Rashmi"
# print("Hello", Name,",Would you like to learn Python today?")

# #####Practice 4
# name="Rashmi"
# print(name.title())
# print(name.lower())
# print(name.upper())



# #####Practice 5
# print("Albert Einstein once said,""A person who never made a mistake never tried anything new.""")


# #####Practice 6
# famous_person="Albert Einstein"
# print(famous_person,"once said,""A person who never made a mistake never tried anything new.""")

# ####Practice 7
# name="  ' Rashmi ' \n 'Jaiswal' "
# print(name.rstrip())
# print(name.lstrip())
# print(name.strip())

# ####Practice 8
# print(5+3) #Addition
# print(5-3) #Substraction
# print(5*3) #Multiplication
# print(5/3) #Devision

# ####Practice 9
# fav_number=18
# print("reveal my favorite number",fav_number)





#########Chapter 3

# #####Practice 1
# names=["Rashmi", "Yashika", "Priti", "Rani"]
# print(names[0])
# print(names[1])
# print(names[2])
# print(names[3])



# ####Practise 2
# names=["Rashmi", "Yashika", "Priti", "Rani"]
# print(names[0],"Hello, How are you?",names[1],"Hello, How are you?",names[2],"Hello, How are you?",names[3],"Hello, How are you?",sep="\n")


# ####Practice 3
# Motorcycle=["Royal","R15"]
# print("I would like to own a" , Motorcycle[0], ".")


# ####Practice 4
# Guest=["Rashmi", "Priti", "Yashika"]
# print("Hey", Guest[0], "please come in night and have dinner with me.")
# print("Hey", Guest[1], "please come in night and have dinner with me.")
# print("Hey", Guest[2], "please come in night and have dinner with me.")


# ####Practice 5
# Guest=["Rashmi", "Priti", "Yashika"]
# Guest[0]="Rani"
# print("Hey", Guest[0], "please come in night and have dinner with me.")
# print("Hey", Guest[1], "please come in night and have dinner with me.")
# print("Hey", Guest[2], "please come in night and have dinner with me.")


####Practice 6
# Guest=["Rashmi", "Priti", "Yashika"]
# print("Hey", Guest[0], "please come in night and have dinner with me.")
# print("Hey", Guest[1], "please come in night and have dinner with me.")
# print("Hey", Guest[2], "please come in night and have dinner with me.")
# Guest.insert(3, "Deepika")
# Guest.insert(4, "Harshika")
# print("I found a bigger dinner table, so i want to invite",Guest[3])
# print("I found a bigger dinner table, so i want to invite",Guest[4])
# Guest.append("Kavita")
# print("I found a bigger dinner table, so i want to invite",Guest[-1])
# Popped_Guest=Guest.pop(-1)
# print("I can invite only two guest for dinner, I am sorry, I can't invite you for dinner", Popped_Guest)
# print(Guest[3] ,"and", Guest[4], "You guyz are still invited for the dinner")
# # del Guest[0]
# # del Guest[1]
# # del Guest[2]
# # del Guest[3]
# # del Guest[4]
# del Guest[:]
# print(Guest)



########Practice 7
# places=["Goa","Delhi","BHU","Mumbai","Saudi"]
# print(places)
# places.sort()
# print(places)
# places.sort(reverse=True)
# print(places)
# places.sort(reverse=True)
# print(places)
# places.reverse()
# print(places)
# places.reverse()
# print(places)
# places.sort()
# print(places)






#Chapter 6
#######A list of dictionary:
# aliens=[]
# for alien_number in range(30):
#     new_alien = {"color" : "green", "points":5, "Speed":"slow"}
#     aliens.append(new_alien)

# for alien in aliens[2:]:
#     print(alien)
# print("....")

#chapter7
# prompt = "\nTell me something, and I will repeat it back to you:"
# prompt += "\nEnter 'quit' to end the program. "
# message = ""
# while message != 'quit':
#      message = input(prompt)
#      print(message)


#######Chapter6 
######Practice1
# Information={"First_name":"Yashika", "Last_name": "Bhowmick" , "age":18, "city":"Raigarh"}
# print(Information)



#####Practice 2
# Fav_numb={"Yashika":7,"Sakshi":8,"Harshika":14}
# print(Fav_numb["Yashika"])
# print(Fav_numb["Sakshi"])
# print(Fav_numb["Harshika"])
    
#chapter9
# class Dog():

#     """A simple attempt to model a dog."""



#     def __init__(self, name, age):
#      """Initialize name and age attributes."""
#      self.name = name
#      self.age = age



#     def sit(self):
#      """Simulate a dog sitting in response to a command."""
#      print(self.name.title()," is now sitting.")




#     def roll_over(self):
#      """Simulate rolling over in response to a command."""
#      print(self.name.title()," rolled over!")

#Practice1
# class Restaurant:
#     """Display Class Restaurant"""

#     def __init__(self,restaurant_name,cuisin_type):
#         """Display retaurant name and cuisin type"""
#         self.restaurant_name = restaurant_name
#         self.cuisin_type = cuisin_type

#     def describe_restaurant(self):
#         """Adding describe_restaurant"""
#         print("Restaurant Name:",self.restaurant_name)
#         print("Cuisin Type:",self.cuisin_type)

#     def open_restaurant(self):
#         print(self.restaurant_name," is open now")

# restaurant = Restaurant("Spice villa", "India")
# print(restaurant.restaurant_name)
# print(restaurant.cuisin_type)

#     #for calling
# restaurant.describe_restaurant()
# restaurant.open_restaurant()


# #Practice2
# class Restaurant:
#     """Display Class Restaurant"""

#     def __init__(self,restaurant_name,cuisin_type):
#         """Display retaurant name and cuisin type"""
#         self.restaurant_name = restaurant_name
#         self.cuisin_type = cuisin_type

#     def describe_restaurant(self):
#         """Adding describe_restaurant"""
#         print("Restaurant Name:",self.restaurant_name)
#         print("Cuisin Type:",self.cuisin_type)

#     def open_restaurant(self):
#         print(self.restaurant_name," is open now")


# restaurant =[ Restaurant("Spice villa", "India"),
#             Restaurant("JK","RGH"),
#             Restaurant("Tulsi","RGH"),
#             Restaurant("Gangaur","RGH")]
# for r in restaurant:
#     print(r.describe_restaurant())
#     print(r.cuisin_type())

# print(restaurant.restaurant_name)
# print(restaurant.cuisin_type)

#     #for calling
# restaurant.describe_restaurant()
# restaurant.open_restaurant()

####Chapter 8
####Passing an arbritrary number of arguments
# def pizza (*toppings):
#     print("The toppings of pizza is",)
#     print(toppings)
# pizza("Cheese")
# pizza("Corn","soya sauce", "chilli sauce")

#######Making an positional and arbitrary arguments
# def pizza(size,*toppings):
#     print(str(size), "We need")
#     print(toppings)
# pizza(16,"cheese")
# pizza(18,"cheese", "Sauce" , "Corn")
        

#####Using arbitrary keyword arguments
# def user(first,last,**user_info):
#     profile = {}
#     profile["first"] = first
#     profile["last"] = last
#     for key, value in user_info.items():
#         profile[key] = value
#     return profile

# user_profile = user("albert", "einstein" , location="princeton", field="Physics")
# print(user_profile)



######Equivalent Function Call:
# def pet(pet, name="dog"):
#     print("I have a,", pet , "It's Name is", name, end=" ")
# pet(pet="willie")

#######Return a valuee:
# def user(first_namee, last_name):
#     """Display Return the value"""
#     fullname = first_namee,last_name
#     return fullname
# leader = user('Mahatma','Gandhi')
# print(leader)


#####MAking an argument optional
# def user(first_namee,last_name, middle_name=""):
#     """Display Return the value"""
#     if middle_name:
#         fullname = first_namee, middle_name,last_name
#     else:
#         fullname = first_namee, last_name
#     return fullname
# leader = user('Mahatma','Gandhi')
# print(leader)
# leader = user('Mahatma','Gandhi','Gandhi')
# print(leader)



#######Returning a dictionary:
# def user(first,last):
#     """Display users firstname and lastname"""
#     details = {"first":first, "Last":last}
#     return details
# detailss = user("Aaluu", "Sabjii")
# print(detailss)


######Using a function with a while loop:\
# def user(first, last):
#     """Display user information and gereet them"""
#     fullname = first , last
#     return fullname
# while True:
#     print("please write your name")
#     firstname = input()
#     lastname = input ()
#     info = user(firstname,lastname)
#     print("Hello", info)
    



####Passing a list:
# def users(names):
#     """Greet users indivisually through list"""
#     for name in names:
#         msg = "hello" + name
#         print(msg)
# list = ["hannah","bannah", "tannah"]
# users(list)



#####Modyfying the list in a function:
# list1 = ["aalu", "brinjal", "pumpkin", "ladyfinger"]
# list2 = [ ]
# while list1 :
#     list3 = list1.pop()
#     print("Veges: ", list3)
#     list2.append(list3)
#     print("The following veges")
#     for veges in list2:
#         print(list2)

#Ch9
#init method for a child class
# class teacher():
#     def __init__(self,name,subject):
#         self.name    = name
#         self.subject = subject

#     def myname(self):
#         user = (self.subject) + " " + self.name
    
# class student(teacher):
#     def __init__(self, name, subject, user):
#         super().__init__(name, subject)
#         self.user = user
# person = student("Rani","Maths","user1")
# print(person.user())
        

#######
# class car():
#     def __init__(self,make,model,year):
#         self.make = make
#         self.model = model
#         self.year = year
#         self.odometer = 0
    
#     def get_descriptive_name(self):
#         long_name = str(self.year) , self.make , self.model
#         return long_name
    
#     def read_odometer(self):
#         print("This Car has", str(self.odometer) , "miles on it")

#     def update_odometer(self, mileage):
#         if mileage >= self.odometer:
#             self.odometer = mileage
#         else:
#             print("You can't roll back an odometer")
        
#     def increment_odometer(self,miles):
#         self.odometer += miles

# class ElectricCar(car):
#     def __init__(self, make, model, year):
#         super().__init__(make, model, year)

# mytesla = ElectricCar("Tesla","Model S", 2016)
# print(mytesla.get_descriptive_name())





# ##########Defining attributes and methods for the child class
# # class ElectricCar(car):
#     def __init__(self, make, model, year):
#         super().__init__(make, model, year)
#         self.batterysize = 70
    
#     def define_battery(self):
#         print("This car has a" , str(self.batterysize) , "Kwh battery")
# mytesla = ElectricCar("Tesla","Model S", 2016)
# print(mytesla.get_descriptive_name())
# mytesla.batterysize()



######Overriding method from the parent class
# class ElectricCar(car):
#     def __init__(self, make, model, year):
#         super().__init__(make, model, year)
#     def fill_gas_tank(self):
#         print("This car doesn't need a gas tank") #Overridee

######Instances as attributes
# class school():
#     def __init__(self,name):
#         self.name = name

# class student():
#     def __init__(self,student_name,school):
#         self.student_name = student_name
#         self.school = school 
# my_school = school("The city of school")
# s1 = student("Ayesha",my_school)

# print(s1.student_name)
# print(s1.school.name)
    


########
# The Car Class 
# class Car():
#     """Making my new car class representing name, model and year"""

#     def __init__(self,name,model,year):
#         """Initiative attributes for describe car"""
#         self.name = name
#         self.model = model
#         self.year = year
    
#     def get_representive(self):
#         """Represent the long name with info of a car"""
#         long_name = str(self.year) , self.model , self.name
#         return long_name
# my_new_car = Car("BMW","MODEl S", 2016)
# print(my_new_car.get_representive())  




########CHapter4
##Accesing elements in a list
# myfirstlist = ["Apple", "ball", "cat"]
# print(myfirstlist)



# ###Index position start 0 , not 1
# myfirstlist = ["Apple", "ball", "cat"]
# print(myfirstlist[0])



# ###Using indivisual values from a list'
# myfirstlist = ["Apple", "ball", "cat"]
# print("My fav. fruit is", myfirstlist[0], "I don't like", myfirstlist[1], "I just like", myfirstlist[2])




# ####Modyfying elements in a list
# myfirstlist = ["Apple", "ball", "cat"]
# myfirstlist[1] = "Banana"
# print(myfirstlist[1])
# print(myfirstlist)


# ####Adding elements to a list
# myfirstlist = []
# myfirstlist.append(0)
# myfirstlist.append(2)
# myfirstlist.append(10)
# print(myfirstlist)



# ######Adding elements to end of a list
# myfirstlist = ["Apple", "ball", "cat"]
# myfirstlist.append("Dog")
# print(myfirstlist)




# #######Inserting elements into a list
# myfirstlist = []
# myfirstlist.insert(0,"Hello")
# myfirstlist.insert(1,"World")
# print(myfirstlist)



# #######Removing elemnts from a list
# #del method
# myfirstlist = ["Apple", "ball", "cat"]
# del myfirstlist[1]
# print(myfirstlist)

# #pop() method
# myfirstlist = ["Apple", "ball", "cat"]
# popped_item = myfirstlist.pop()
# print(popped_item)


# #Value method
# myfirstlist = ["Apple", "ball", "cat"]
# myfirstlist.remove("ball")
# print(myfirstlist)


# ######Sorting a list permanently with the sort method
# myfirstlist = ["bpple", "all", "cat"]
# myfirstlist.sort()
# print(myfirstlist)


# ####sorting a list temorarily with the sorted function
# myfirstlist = ["Koi", "To", "Hai"]
# print(myfirstlist)
# print(sorted(myfirstlist))
# print(myfirstlist)


# #####Printing a list in reverse order
# myfirstlist = ["Koi", "To", "Hai"]
# myfirstlist.reverse()
# print(myfirstlist)

# ###Finding the length of a list
# myfirstlist = ["Koi", "To", "Hai"]
# print(len(myfirstlist))
# print(myfirstlist)


# ###Looping through a entire list
# myfirstlist = ["Koi", "To", "Hai"]
# for value in myfirstlist:
#     print(value)

# ###Doing more work within a for loop
# myfirstlist = ["Apple", "Ball", "Cat"]
# for firtlist in myfirstlist:
#     print("i like this", firtlist)


# ####Doing something after a for loop
# magicians = ['alice', 'david', 'carolina']
# for magician in magicians:
#     print(magician.title() + ", that was a great trick!")
#     print("I can't wait to see your next trick, " + magician.title() + ".\n")
# print("Thank you, everyone. That was a great magic show!")


# ####Using the range
# for value in range(1,10):
#     print(value)

# ####Using range to make a list of numbers
# numbers = list(range(1,11))
# print(numbers)


# #####Simple statistics with a list of a number
# digits = [1,2,3,4,5,6,7,8,9,0]
# minimum = min(digits)
# max(digits)
# sum(digits)
# print('minimum=',minimum)


# #####List comprehensions
# square = [value ** 2 for value in range(1,11)]
# print (square)


# #####slicing a list
# magicians = ['alice', 'david', 'carolina']
# print(magicians[0:3])
# print(magicians[:])
# print(magicians[0])
# print(magicians[:1])


# #####Looping through a slice
# alphabates = ["apple","ball","cat"]
# print("here is the my fav. alphabets")
# for alphabet in alphabates:
#     print(alphabet[0:2])

# ####Copying a list
# alphabates = ["apple","ball","cat"]
# print(alphabates[:])

# ###Looping through tuple
# value = (30,50)
# for values in value:
#     print(values)

# ###Writing over a tuple
# alue = (50,100)
# for values in value:
#     print("modified tuple")
#     print(values)


# Chapter8
# Defining a function
# def greet_user():
#     print("hello")
# greet_user()

# #Passing info to a function
# def greetuser(name):
#     print("hello", name.title())
# greetuser("Rani")



# ####Passing arguments(Positional)
# def greetuser(name, age ):
#     print("hello",name.title(), "Your age is" ,age, "Right?" )
# greetuser("Rani", 19)


# #####Multiple function call
# def greetuser(name, age ):
#     print("hello",name.title(), "Your age is" ,age, "Right?" )
# greetuser("Rani", 19)
# greetuser("Priti", 30)
# greetuser("Lata", 20)

# ####keyword arguments
# def greetuser(name, age):
#     print("Hello", name.title(),"are you", age, "+?" )
# greetuser(name= "lata", age= 18)


# ####Default values
# def greetuser(name="lata", age=18):
#     print("Hello", name.title(),"are you", age, "+?" )
# greetuser()


# ####equivalent function call
# def greetuser(name, age):
#     print("Hello", name.title(),"are you", age, "+?" )
# greetuser(name= "lata", age= 18)
# greetuser("priti", 30)


# ###Return Value
# def scold(name):
#     return name.title(), "What kind of behaviour is this?"
# print(scold("Ume"))

# ####Making an argument optional
# def user(first, last, middle=''):
#     if middle:
#         fullname = first.title() ,middle.title(), last.title()
#     else:
#         fullname = first.title(), last.title()
#     return fullname 

# name = user("deepika", "dewangan")
# print(name)
# name2 = user("leo", "jeen", "marrie")
# print(name2)

# ###Returning a dictionary
# def user(first, last):
#     dics = {"first" : first, "last" : last}
#     return dics
# username = user("Deepika", "Dewangan")
# print(username)

######Using a function with a while loop
# def user(first, last):
    # fullname = first.title(), " " , last.title()
# def user(first, last):
#     # return f"{first.title()} {last.title()}"
#     fullname = first.title() + " " + last.title()
#     return fullname
# while True:
#     print("Tell me your name:")
#     f_name = input("Enter first name= ")
#     l_name = input("Enter last name= ")
        
#     fullname = user(f_name , l_name)
#     print(fullname)


#########Passing a list



######Dictionary
# user = { "name": "Aman"}
# address = {"city":"Mumbai"}

# user = {
#     "name" : "priya",
#         "addres" : {
#             "city" : "raigarh",
#             "pincode" : "123456"
#         }
    
# }

# print(user["addres"]["city"])


# arr = [3, 4, 5, 3]

# for i in arr :
#     print(i)



# i = 1 
# n = int(input())
# for i in range(n):





    


















































#Chapter8
#######Practice 1
# def display_message():
#     """About Learning from this Chapter"""
#     print("Hey Everyone,What you are learning about this chapter?")
# display_message()


#######Practice 2
# def favourite_book(bookname):
#     """About Favourite book"""
#     print("My favourite book is ,",bookname)
# favourite_book("Alice in wonderland.")
    
########Practice 3
# def make_shirt(size,message):
#     """Size of a shirt and message printed on it"""
#     print("Size of the shirt is,", size)
#     print("The message print on tshirt,", message)
# make_shirt(size="s",message="Possesion")   

#######Practice 4
# def make_shirt(size):
#     """Display different type of message"""
#     print("Shirts are large by default....")
#     print("Here is the", size , "size of shirts")
# make_shirt("L")

#######Practice 5
# def describe_city(city,country="India"):
#     print(city, "is in",country)
# describe_city("Raipur",)
# describe_city("Bilaspur",)
# describe_city("Bhutan","Nepal")

######Practice 6
# def city_country(city,country):
#     print(city,",",country)
#     return city_country()
# city_country("Raipur","CG")
# city_country("Bilaspur","CG")
# city_country("Raigarh","CG")

#######Practice 7
# def make_album(artistname,albumtitle):
#     music_album={"artist":artistname,"album": albumtitle}
#     return music_album
# music=make_album("Dhwani Bhanusali","Vaste")
# music1=make_album("Dhwani Bhanusali","Leja re")
# music2=make_album("Dhwani Bhanusali","Tum Ho")
# print(music)
# print(music1)
# print(music2)


########Practice 8
# def make_album(artistname,albumtitle):
#     while True:
#         print("\n Please Enter an album's artist name and Enter Title:")
#         artist_name=input("Album's Name= " )
#         album_title=input("Enter Title= " )
#         music=make_album(artist_name,album_title)
#         print(music)

# def make_album(artistname, albumtitle):
#     music_album = {
#         "artist": artistname,
#         "album": albumtitle
#     }
#     return music_album


# while True:
#     print("\nEnter album details (type 'q' to quit)")

#     artist_name = input("Artist Name: ")
#     if artist_name == 'q':
#         break

#     album_title = input("Album Title: ")
#     if album_title == 'q':
#         break

#     music = make_album(artist_name, album_title)
#     print(music)


########Practice 9"
# magicians=["A", "B", "C"]
# def show_magicians(magicians):
#     print(magicians)
# show_magicians(magicians)
    

#########Practice 10
# magicians=["A", "B", "C"]
# def show_magicians(magicians):
#     print(magicians)
# show_magicians(magicians)
# def make_great(phrase):
#     print(phrase,magicians)
    
# show_magicians("The Great",magicians[0])
# show_magicians("The Great",magicians[1])
# show_magicians("The Great",magicians[2])



# from collections import OrderedDict
