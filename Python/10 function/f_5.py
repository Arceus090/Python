# number = 1
# count = 0

# for i in range(1,number+1):
#     if number%i==0:
#         count=count +1

# if count == 2:
#     print ("prime")
# else:
#     print ('Not Prime')


# def is_prime(num):
#     count=0
#     for i in range(1,num ** 0.5):
#         if num%i==0:
#             count=count +1
#     if count == 2:
#         print ("prime")
#     else:
#         print ('Not Prime')
# a= int(input('enter a number: '))
# is_prime(a)

def is_prime(num):
    count = 0
    for i in range(2, num ** 0.5):
        if num % i == 0:
            return True
    return False

# Print the first 15 prime numbers
prime_count = 0
num = 2

while prime_count < 15:
    if is_prime(num):
        print(num)
        prime_count += 1
    num += 1

    


