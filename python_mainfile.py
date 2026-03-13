#a=int(input("Enter any value:"))
#b=int(input("Enter any value:"))
#res=a+b
#print(res)

#a=int(input("Enter any value:"))
#num=int(a%10)
#remainder=int(a/10)
#print(num)
#print(remainder)

#no=int(input("Enter any value:"))
#num=int(no%10)
#n2=int(no/10)
#res=num+n2
#print(res)

#no = int(input("Enter any value: "))
#num = no % 10
#n2  = no // 10
#num1 = n2 % 10
#n3  = n2 // 10
#res = num + num1 + n3
#print(res)

#no = int(input("Enter any value: "))
#num = no % 10
#n2  = no // 10
#num1 = n2 % 10
#n3  = n2 // 10
#num2 = n3 % 10
#n4  = n3 // 10
#num3 = n4 % 10
#n5  = n4 // 10
#res = num + num1 + num2 + num3+n5
#print(res)

#n=int(input("Enter any value n: "))
#x=int(input("Enter any value x: "))
#sum=1
#for i in range(1,n):
#    sum=sum+(x**i)/i
#print(sum)

#for i in range(1,8):
#    for j in range(1,10):
#        print(i,end="")
#    print()

#n=1
#for i in range(1,8):
#    for j in range(1,10):
#        print(n,end="\t")
#        n=n+1
#    print()

#ch=1
#for i in range(1,8):
#    for j in range(1,10):
#        print(ch,end="\t")
#        ch=ch+1
#    print()

#def add():
#    a = int(input("enter any value: "))
#    b = int(input("enter any value: "))
#    res = a + b
#    print(res)

#if __name__ == '__main__':
#    add()

#def add(x,y):
#    res = x + y
#    print(res)
#if __name__ == '__main__':
#    a = int(input("enter any value: "))
#    b = int(input("enter any value: "))
#    add(a,b)

#def add(x,y):
#    res = x + y
#    return res
#if __name__ == '__main__':
#    a = int(input("enter any value: "))
#    b = int(input("enter any value: "))
#    result=add(a,b)
#    print(result)

#def add(x,y):
#    res1 = x + y
#    res2 = x - y
#    res3 = x * y
#    res4 = x / y

#ls=[]
#print(type(ls))
#ls=list()
#print(type(ls))

#ls=[1,2,3,4,5]
#print(ls)
#for i in range(len(ls)):
#    print(ls[i])

#for x in ls:
#    print(x)

#ls=[1,2,3,4,5]
#ls.append(6)
#print(ls)

#ls=[1,2,3,4,5]
#print(ls)
#print(ls[0])
#print(ls[-3])
#ls[0]=10
#print(ls)

#ls = [1,2,3,4,5,6,7,8,9,10]
#print(ls)
#print(ls[0:5])
#print(ls[5:10])
#print(ls[3:6])
#print(ls[2:8])
#print(ls[2:])
#print(ls[0:10:2])

#S="Hello World"
#print(S)
#print(S[0])
#print(S[-3])
#print(S[0:5])
#print(S[6:11])
#print(S[3:6])
#print(S[::-1])

#no=2345
#s=str(no)
#s=s[::-1]
#s=int(s)
#print(s)
#print(type(s))

#S = "Hello World"
#reversed_str = ""
#for i in range(len(S) - 1, -1, -1):
#    reversed_str += S[i]
#print(reversed_str)


# Q1. Write a program to check whether a number is even or odd.
#a = int(input("Enter a number : "))     
#if (a % 2 == 0):                        
#    print("Input is even")              
#else:                                   
#    print("Input is odd")               


# Q2. Write a program to find the largest of three numbers.
#a = int(input("Enter a : "))            
#b = int(input("Enter b : "))            
#c = int(input("Enter c : "))            
#if (a > b and a > c):                   
#    print("Input a is largest")         
#elif (b > c and b > a):                 
#    print("Input b is largest")         
#elif (c > a and c > b):                 
#    print("Input c is largest")        
#else:                                  
#    print("Incorrect input")            


# Q3. Check whether a number is positive, negative, or zero.
#a = int(input("Enter a number : "))     
#if (a > 0):                            
#    print("Input is positive")          
#elif (a < 0):                           
#    print("Input is negative")          
#else:                                   
#    print("Input is zero")              


# Q4. Write a program to check whether a number is divisible by both 3 and 5.
#a = int(input("Enter a number : "))     
#if (a % 3 == 0 and a % 5 == 0):        
#    print("Input is divisible by both 3 and 5")  
#else:                                   
#    print("Not divisible")              


# Q5. Write a program to print numbers from 1 to N.
#N = int(input("Enter a number : "))     
#for i in range(1, N + 1, 1):           
#    print(i)                            


# Q6. Write a program to print all even numbers from 1 to N.
#N = int(input("Enter a number : "))     
#for i in range(1, N + 1, 1):          
#    if (i % 2 == 0):                    
#        print(i)                        


# Q7. Write a program to calculate the sum of first N natural numbers.
#N = int(input("Enter a number : "))     
#sum = 0                                 
#for i in range(1, N + 1, 1):           
#    sum = sum + i                       
#print(sum)                              


# Q8. Write a program to calculate the factorial of a number.
#N = int(input("Enter a number : "))     
#fact = 1                                
#for i in range(1, N + 1, 1):           
#    fact = fact * i                     
#print(fact)                             


# Q9. Write a program to print the multiplication table of a number.
#N = int(input("Enter a number : "))     
#for i in range(1, 11):                 
#    print(N, "x", i, "=", N * i)       


# Q10. Write a program to count the number of digits in a number.
#N = input("Enter a number : ")          
#count = 0                              
#for i in N:                            
#    count = count + 1                   
#print(count)                           


# Q11. Write a program to reverse a number.
#n = int(input("Enter a number- "))      
#rev = 0                                 
#while n > 0:                            
#    rem = n % 10                        
#    rev = rev * 10 + rem                
#    n = n // 10                         
#print("Reverse number is -", rev)       


# Q12. Write a program to check whether a number is palindrome.
#n = int(input("Enter a number - "))     
#rev = 0                                 
#temp = n                                
#while n > 0:                            
#    rem = n % 10                        
#    rev = rev * 10 + rem               
#    n = n // 10                         
#if temp == rev:                         
#    print("Palindrome")                 
#else:                                   
#    print("Not Palindrome")             

# Q13. Write a program to find the sum of digits of a number.
#n = int(input("Enter a number : "))     
#sum = 0                                
#while n != 0:                           
#    d = n % 10                         
#    sum = sum + d                       
#    n = n // 10                         
#print("Sum = ", sum)                    


# Q14. Write a program to check whether a number is an Armstrong number.
#n = int(input("Enter number : "))       
#sum = 0                                 
#temp = n                                
#while n > 0:                            
#    rem = n % 10                        
#    sum = sum + rem ** 3                
#    n = n // 10                         
#if sum == temp:                         
#    print("Armstrong")                  
#else:                                 
#    print("Not Armstrong")              

#N = int(input("Enter a number : "))    
#for i in range(0, N + 1, 1):           
#    if (i % 7 == 0):                    
#        print(i, "is divisible by 7")  

#ar = [1, 2, 3, 4, 5] 
#total = 0
#for i in range(len(ar)):
 #   total = total + ar[i]
#print(total)    

#max and min elements without using built in functions
#ar = [1, 2, 3, 4, 5]
#max = ar[0]
#min = ar[0]
#for i in range(len(ar)):
    #   if ar[i] > max:
   #        max = ar[i]
  #     if ar[i] < min:
 #         min = ar[i]
#print("Max is ", max)
#print("Min is ", min)

#remove duplicates from unsorted array
#ar = [1, 2, 3, 2, 4, 5, 1]
#unique = []
#for i in range(len(ar)):
 #      if ar[i] not in unique:
  #         unique.append(ar[i])

#print(unique)

#n=int(input())
#a=int(input())
#b=int(input())  
#a,b=map(int,input().split())
#a,b,c=map(int,input().split())
#arr=list(map(int,input().split()))
#arr=eval(input())

#def remove_duplicates(arr):
 #   pass

#if __name__ == '__main__':
#    arr = [1, 2, 3, 2, 4, 5, 1]
#    unique = remove_duplicates(arr)
#    print(unique)

# in and not in operator in python
#ls = [1, 2, 3, 4, 5]
#if 3 in ls:
 #   print("3 is present in list")
#else:
#  print("3 is not present in list")
#print(3 in ls)
# print(6 in ls)

# for i in range(1, 11):
#     if i==5:
#         #break
#         #continue
#     print(i)

#j = 10

#for i in range(1, 6):
 #   if i == 3:
  #      continue

   # while j >= 6:
    #    if j == 8:
     #       j -= 1
      #      continue
        
       # print(i, end="\t")
        #print(j)
        #j -= 1
        #break



