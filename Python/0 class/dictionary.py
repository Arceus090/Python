#dictionary
student_info ={1:"John", 2:"ram",3:"ok",4:"lool"}
print(student_info)

#nested dictionary
student1_info={1:{'name':'alison','course':'python'},2:{'name':'Abhishu','course':'DS'}}
print(student1_info)

#method 1
roll_1_record = student_info[1] #1 = key
print(roll_1_record)



#method 2
roll_1_record = student_info.get(2,'not found') 
print(roll_1_record)

#retrieving data in dict

# get will remove but not update
roll_2_record = student1_info.get(2) 
print(roll_2_record)

roll_2_record_c = student1_info.get(2).get('course')
print(roll_2_record_c)

#adding data in dict
student_info[5]='Randy'
print (student_info)
#modifying data in dict
student_info[1]='Cena'
print (student_info)

#.keys function

dict_keys = student_info.keys()
print(dict_keys)


#.values function

dict_values = student_info.values()
print(dict_values)

#items (it gives tuple of both keys and values)
dict_items = student_info.items()
print(dict_items)

#empty dictionary == student_info.clear()

# removing data

roll_2_record = student1_info.pop(2) 
print(roll_2_record)

#to find no of items in a dict == len()

#copying data == .copy()

dict_1 = {'one':'uno','two':'des'}
dict_2 = {'three':'tres','four':'quatro'}
dict_1.update(dict_2)

print(dict_1)


# in || not in  ('uno' in dict_1 ) 



# From python 3.7 dictionary is ordered



