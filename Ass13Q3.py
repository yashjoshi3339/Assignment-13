num=int(input("enter number"))
div=0
for i in range(1,num):
    if num % i ==0:
        div +=i
if div == num and num >  0:
    print("perfect")
else:
    print("not perfect")