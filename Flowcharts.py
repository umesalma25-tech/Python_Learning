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


######
#*
# **
# * *
# *   *
# *****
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



#####Find Hcf of n numbers
# n = int(input("Enter number= "))
# first = int(input())
# min = first
# i = 2
# while i <= n:
#     num = input("Enter= ")
#     while num < min:
#         min = num
#         i += 1
#     c = 2
#     while c <= min:
#         while num % c == 0:
#             while min % c == 0:
#                 hcf = c
#                 c += 1
#             hcf = hcf
#         hcf = hcf
#     print(hcf)




#####Find third max of n  numbers:)
# n = int(input("Enter Number= "))
# if n > 3:
#     a = int(input("Enter number= "))
#     b = int(input("Enter number= "))
#     c = int(input("Enter number= "))
#     if a > b:
#         t = a
#         a = b
#         b = t
#     if b > c:
#         t = b
#         b = c
#         c = t
#     if a > b:
#         t = a
#         a = b 
#         b = t
#     max3 = a 
#     max2 = b
#     max1 = c
#     i = 4
#     while i <= n:
#         num = int (input("Enter Number= "))
#         if num > max1:
#             max3 = max2
#             max2 = max1
#             max1 = num
        
#         else:
#             if num > max2:
#                 max3 = max2
#                 max2 = num
#             else:
#                 if num > max3:
#                     max3 = num
#         i += 1
#     print(max3)
# # print("Not defined")   





########Find maxx and min of n numbers
# n = int (input("enter= "))
# num = int(input("Enter = "))
# max = num
# min= num
# c = 2
# while c <= n:
#     num2 = int(input("Enter= "))
#     while num2 > max:
#         max = num2
#     while num2 < min:
#         min = num2
#     c += 1


#######Find fibonacci series
# n = int(input("Enter number= "))
# s = 0
# i = 1
# c = 2
# while c < n:
#     sum = s + i 
#     print(sum, end="  ")
#     s = i
#     i = sum
#     c += 1



######2sq/2
# x = int(input("enter= "))
# n = int(input("enter= "))
# s = 0 
# i = 1
# while i <= n:
#     c = x**i/i
#     s += c
#     i += 1
# print(s)



# #######2nd
# x= int(input("enter= "))
# n = int(input("enter= "))
# s = 0 
# i = 1
# while i <= n:
#     p = 2*i - 1
#     c = x**p/p
#     while i % 2 == 0:
#         s = s - c
#         i += 1
#     s = s + c
# print(s)



# #######3rd
# x= int(input("enter= "))
# n = int(input("enter= "))
# s = 0 
# i = 1
# p = 1
# while i <= n:
#     f = 1
#     c = 1
#     while c <= p:
#         f = f*c
#         c += 1
#     sr = x**p/f
#     while i/2 == 0:
#         s = s - sr
#         p += 2
#         i += 1
#     s = s + sr
#     p += 2
#     i += 1
# print(s)

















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
# 







########################Arrayy
# arr = [2,3,4]
# output
# 2
# 3
# 4
# i = 0
# arr = []
# n = int(input("Enter = "))
# while i < n:
#     num = int(input("Numbers= "))
#     arr.append(num)
#     print(arr[i])
#     i += 1



#arr = [2,3,4]
#output
# 4
# 3
# 2
# arr = []
# n = int(input("Enter= "))

# i = 0
# while i < n:
#     num = int(input("Numbers= "))
#     arr.append(num)
#     i += 1

# x = n - 1
# while x >= 0:
#     print(arr[x])
#     x -= 1




#arr = [3,4]
# n = 2(No)
#n = 3(Yes)


# n = int(input("Enter: "))
# i = 0
# arr=[]
# while i < n:
#     num = int(input("Numbers= "))
#     arr.append(num)
#     i += 1
#     x = arr
#     while x == arr[i]:
#         print("Yes")
#         i += 1
#     print("No")

# n = int(input("Enter: "))
# i = 0
# arr = []

# while i < n:
#     num = int(input("Numbers= "))
#     arr.append(num)
#     i += 1

# i = 0
# found = False

# while i < len(arr):
#     j = i + 1
#     while j < len(arr):
#         if arr[i] == arr[j]:
#             found = True
#             break
#         j += 1
#     if found:
#         break
#     i += 1

# if found:
#     print("Yes")
# else:
#     print("No")


###Vanshika
# a = int(input("Enter Number = "))
# b = int(input("Enter Number = "))
# c = int(input("Enter Number = "))
# d = int(input("Enter Number = "))

# if a < b:
#     if a < c:
#         if a < d:
#             if b < c:
#                 if b < d:
#                     if c < d:
#                         print(d)
#                     else:
#                         print(c)
#                 else:
#                     print(b)
#             elif c > d:
#                 print(d)
#             elif b < d:
#                 print(b)
#             else:
#                 print(d)
#         elif c > b:
#             print(c)
#         else:
#             print(b)
#     elif b > c:
#         if b < d:
#             print(b)
#         else:
#             print(d)
#     elif a > d:
#         print(d)
#     else:
#         print(a)

# a = int(input("ENter number= "))
# i = 2
# isPrime = True
# while i < a:
#     if a % i == 0:
#         isPrime = False
#         break
#     else:
#         i += 1
# if isPrime:
#     print("Prime number")
# else:
#     print("Not prime number")


