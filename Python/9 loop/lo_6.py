set_list={1,4,5,7,8,11,12,15,18}
new_list=[]

for i in set_list:
    if i==5:
        continue
    elif i ==15:
        break
    else:
        if i%2==0 :
            a=i*3
            new_list.append(a)
        else:
            b=i*2 
            new_list.append(b)
print (new_list)