def process_withdrawals(balance, *withdrawals):
    messages = []
    index = 0

    while index < len(withdrawals):
        amount = withdrawals[index]

        if balance >= amount:
            balance -= amount
            messages.append(f"Withdrawn: {amount}")
        else:
            messages.append(f"Insufficient funds for requested amount: {amount}")

        index += 1

    messages.append(f"Remaining Balance: {balance}")
    return messages


balance = 1000
# withdrawals = [200, 500, 400, 100, 300]

result = process_withdrawals(balance, 200,300,400,500)

for message in result:
    print(message)