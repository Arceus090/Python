courses={'course':['python','java'],'duration':[3,4]}
print (courses)
offered_course = courses.get('course')
c= 'python' in offered_course
print(c)
print(offered_course)