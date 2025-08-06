# 2. Calculate amount returned after 3 months
principal = float(input("Enter the deposited amount (Rs): ")) 
time = 3 / 12  # 3 months so for year is 3/12
rate = float(input("Enter the annual interest rate (%): "))  
interest = (principal * time * rate) / 100  
amount_returned = principal - interest 
print("Interest earned: Rs",interest)
print("Amount returned after 3 months: Rs ",amount_returned)