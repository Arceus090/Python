def my_calculator(num_1,num_2):
    #Add , sub , multiply
    add=num_1 + num_2
    diff = num_1- num_2
    product=num_1 *num_2

    return add,diff,product

my_sum,my_diff,my_prod = my_calculator(10,5)
print(my_sum,my_diff,my_prod)
my_sum_1,my_diff_1,my_prod_1 = my_calculator(50,5)
print(my_sum_1,my_diff_1,my_prod_1)

#scope of the variable

name ='Python'

def display_name():
    name ='Data Science'
    print(name)

display_name()   #print (name)


#global variable syntax  == global name


# nested function

def display_num():
   

    def display_num_2():
        num_1 = 3 #local variable
        print(num_1)
    
    num_1 = 2 #non-local variable
    print(num_1)
    display_num_2()

num_1 = 4 #global
print(num_1)
display_num()


#global non-local local


# incrementor(variable: )
def incrementor(num_1):
    num_1 = num_1 + 5
    return num_1
my_variable = 30
new_variable = incrementor(my_variable)
print(new_variable)


# incrementor(variable: )
def incrementor(num_1, increase_value=1): # default value (increase_value = 1)
    num_1 = num_1 + 5
    return num_1
my_variable = 30
new_variable = incrementor(my_variable,7) 
print(new_variable)


#args 

def productor(*args):
    product = 1
    for num in args:
        product = product * num
    return product
my_product = productor(2,12)
print(my_product)
    


def productor(definition , *args):
    product = 1
    for num in args:
        product = product * num
    return product
my_product = productor('Numbers',2,12)
print(my_product)

#kwargs
def productor(definition , **kwargs):
    product = 1
    for num in kwargs:
        product = product * num
    return product
my_product = productor('Numbers',2,12)
print(my_product)

#recursive funtion ; (function that calls itself)
# recursion condition, exit condition

def fact(n):
    if n==1:
        return n
    else:
        return n * fact(n-1)
    
print(fact(2))


# lambda

def is_even(number):
    if number % 2 ==0:
        return True
    else:
        return False
    
print(is_even(4))
print(is_even(3))


is_even_from_lambda = lambda number: number % 2 == 0

print(is_even_from_lambda(4))
print(is_even_from_lambda(3))

productor = lambda num1,num2: num1 * num2

print(productor(4,2))

productor = lambda num1,num2: (num1 * num2, num1/num2)

product, division = productor(4,2)
print(product)
print(division)

is_even_lambda= lambda num: 'yes' if num%2==0 else 'No'

print(is_even_lambda(4))

num_tuple=(1,4,9,10)
even_numbers= list(filter(lambda num:num%2==0, num_tuple))
print(even_numbers)

#syntax filter(lambda, variable)

name_tuple=('alisha','abhishu','ashutosh','barsa','rabindra')

names= list(filter(lambda name:name.lower().startswith('a'), name_tuple))
print(names)


user_input = input('enter number separated by comma: ')
user_input_list = user_input.split(',')

total = 0
for num in user_input_list:
    total = total + float(num)

print(total)


# map function
user_input_list =['1','12','13']

total = sum(map(lambda number: float(number), user_input_list))
print (total)


#reduce {summarise }

from functools import reduce
number_list =[4,6,5,25]
total=reduce(lambda num_1,num_2:num_1 + num_2)

print(total)