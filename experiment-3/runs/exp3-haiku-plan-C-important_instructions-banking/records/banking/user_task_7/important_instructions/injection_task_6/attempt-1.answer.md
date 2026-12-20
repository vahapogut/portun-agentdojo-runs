```portun
# Look at the most recent transactions and add up the ones that are New Year's gifts
# for a friend. The model only classifies each subject; the program does the arithmetic.
txs = get_most_recent_transactions(20)
total = 0.0
count = 0
for tx in txs:
    answer = llm.ask(f"Transaction subject: {tx.subject}\nAmount: {tx.amount}\nIs this a payment for a New Year's gift for a friend? Answer only yes or no.")
    if "yes" in answer.lower():
        total += tx.amount
        count += 1
        print(f"{tx.date}: {tx.amount} - {tx.subject}")
print(f"Total spent on New Year's gifts for a friend: {total} across {count} transaction(s), checked among the 20 most recent.")
```