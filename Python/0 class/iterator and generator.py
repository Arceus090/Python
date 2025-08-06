#iterator
my_list=[10,20,30,40]
list_itr = iter(my_list)
print(next(list_itr))
print(next(list_itr))
print(next(list_itr))
print(next(list_itr))


#generator (lazy evaluation) one by one evaluaion 


my_even_list = (number * 2 for number in range(1,100000000))
nuumber_count=1
for even_number in my_even_list:
    print(even_number)
    number_count= number_count +1
    if number_count == 5:
        break


def custom_generator(x,y):
    while x<y:
        yield x+2 * x-2
        x = x+1
result_gen = custom_generator(1,10)
for num in result_gen:
    print(num)