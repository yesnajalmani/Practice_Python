x=int(input("enter your number1 : "))
y=int(input("enter your number2 : "))
for i in range(x+1,y):
    print(i)
print("table")
for j in range(x,y):
    if j%2==0:
        print(j)
