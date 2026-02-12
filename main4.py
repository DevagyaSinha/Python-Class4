n=int(input("Enter the num "))
if n<1 :
   for i in range(2,n+1) :
       if n%1==0 : 
        print(f"{n} is a prime number ")
       else :
          print (f"{n} is not a prime number")
else:
   print(f"{n}is a prime number ")