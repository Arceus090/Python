#factorial

n = int(input("Enter a number: "))
f=1
for i in range(1, n+1):
    f = f * i
print (f)


#while

n = int(input("Enter a number: "))
f=1
while n>0:
    f=f*n
    n-=1
print (f)

