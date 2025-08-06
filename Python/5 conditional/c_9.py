balance = 500  
withdrawal_amount = float(input("\nEnter amount to withdraw: "))

if withdrawal_amount <= balance:
    balance -= withdrawal_amount
    print(f"Withdrawal successful. New Balance: {balance:.2f}")
else:
    print(f"Insufficient balance. Current Balance: {balance:.2f}")