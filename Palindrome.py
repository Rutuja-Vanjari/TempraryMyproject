snum=input("enter number")
inum=int(snum)
result=0
temp=inum
rem=0

while temp!=0:
	rem=temp%10
	result=(result*10)+rem
	temp=temp//10

if temp==inum:
	print(inum,"is palindrome")
else:
	print(inum,"is not palindrome")