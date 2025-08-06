student_record = { '9843':{'course': 'Python','name': 'abc','present': 'True'}, 
                  '984':{'course': 'Python','name': 'efg','present': 'False'}}
for value in student_record.values():
    if value['course']=='Python' and value['present']=='False':

        print(value['name'])
   