t = (1,4,7,12,17,20)
sum = 0
even_num=[]
for i in t:
    if i%2==0:
        even_num.append(i)
        sum = sum + i  
print (f"even numbers are {even_num}")  
print (f"Sum of even numbers = {sum}")
