fruit_list=['Apple','Banana','Orange','grape','Watermelon','avocado','dragon fruit']
new_list=[]
for i in fruit_list:
    if i.lower().startswith('a'):
        new_list.append(i.upper())
    else:
        new_list.append(i.lower())

print(new_list)

#comprehension
fruit_list = ['Apple', 'Banana', 'Orange', 'grape', 'Watermelon', 'avocado', 'dragon fruit']

new_list = [i.upper() if i.lower().startswith('a') else i.lower() for i in fruit_list]

print(new_list)
