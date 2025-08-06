import random

random_generated_number = random.randint(1, 6)  # random ma (1,6)= 6 is inclusive
print(random_generated_number)
random_generated_number = random.random()  # 0-1 random decimal number

list_card = list(range(2, 11))
list_card.extend(["A", "J", "Q", "K"])

random_choice = random.choice(list_card) # euta matrai garxa choice le
abhishu = random_3_choice = random.sample(list_card, 3) # sample le multiple
#for item in abhishu:
#    remove(item)

print(random_3_choice)
random.shuffle(list_card)



import math

