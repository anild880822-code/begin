
n=int(input("enter limit\n"))
def sumofnat():
 sn=0
 print("the natural numbers are")
 for i in range(1,n+1):
   print(i)
 print("the sum natural numbers are")
 for i in range(1,n+1):
   sn=sn+i
 print(sn)
sumofnat()