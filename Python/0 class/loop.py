# # range (0 ......... 10)
# for num in range(11):
#     print(num**2)

# #
# list_1=['Nepal', 'USA','Australia']
# for country in list_1:
#     print(country.upper())

# #

# number=3
# for iterator in range(1,11):
#     product=number * iterator
#     print(f"{number} * {iterator:2} = {product:2}")

# # nested loop
# number_range = range(1,4)
# product_range = range(1,5)
# for number in number_range:
#     print()
#     for iterator in product_range:
#         print(f"{number} * {iterator:2} = {product:2}")

# #
# student_list='Abhishu'

# for student_name in student_list:
#     print(student_name.upper())

# #
# dict_1={'name':'Abhishu', 'course':'Python'}
# for key, value in dict_1.items():
#     print (f"{key}={value}")


# #
# wt_list =[40,90,80,50]
# height =[5,3,4,8]

# total_items=len(wt_list)
# bmi_list=[]

# for i in range(total_items):
#     bmi_value= round(wt_list[i]/ (height[i] **2),2)  #round use( 6.666667 = 6.68)
#     bmi_list.append(bmi_value)

# print(bmi_list)

# #zip method == combine


# wt_list =[40,90,80,50]
# height =[5,3,4,8]

# combine_items=zip(wt_list,height) #(40,5),(90,3)
# bmi_list=[]

# for wt_value,h_value in combine_items:
#     bmi_value= round(wt_value/ (h_value **2),2)  #round use( 6.666667 = 6.68)
#     bmi_list.append(bmi_value)

# print(bmi_list)


# #pythontutor for in detail explanation and visualization of loop 

# #while loop

# a=5
# while a<=10:
#     print (a)
#     a += 1


#break    and continue

# comprehension 


#using loop
theory_mark=[50,45,60,30,80]
total_mark = list()
for i in theory_mark:
    i=i+20
    total_mark.append(i)
print (total_mark)

#using comprehension
total_mark =[mark +20 for mark in theory_mark]
print(total_mark)

total_mark =[mark +20 for mark in theory_mark if mark >= 55]
print(total_mark)

# new_list = [assignment  iteration  condition]

theory_mark=[50,45,60,30,80]
total_mark = list()
for i in theory_mark:
    if i <= 55:
        total_mark.append(i)
        continue
    i=i+20
    total_mark.append(i)
print (total_mark)

total_mark =[mark +20 if mark>=55 else mark for mark in theory_mark ]
print(total_mark)


# new_list = [value1 if condition else value2  iteration  ]
